"""picoBit MON 2..7: extract persistent candidates; compare on original validation."""
from __future__ import annotations
import argparse
import csv
import io
import json
import math
import os
import re
from pathlib import Path
import shutil
import tempfile
import time
import numpy as np
from export import (atomic_text, sha256, derive_params, infer_fp32, generate_header, error_stats)
from quantization import (EXPORT_VERSION, MODES, quantize_params, infer_quantized,
                          unpack_layer, generate_quantized_header, storage_info)
from train import (checkpoint_read, read_prepared, predict_np, measures, INPUT_DIM,
                   fen_to_features, evaluate_sargon)
import chess

SCHEMA='picobit-quantization-batch-v1'
HEADER_COMMENT='/* CANDIDATO EXPERIMENTAL: consultar comparison.json antes de promover. */\n'
DIMS={'w1':(64,781),'w2':(64,64),'outw':(1,64)}
CANDIDATE_VERSION=1
BATCH_VERSION='0.1.45'


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_json(path, data):
    atomic_text(path,json.dumps(data,indent=2,ensure_ascii=False,allow_nan=False)+'\n')


def source_plan(run,ck,info):
    if info.get('format')!='picobit-residual-nnue-fp32-manifest-v1':
        raise ValueError('Manifiesto no compatible con picoBit residual FP32')
    cfg=ck['config']
    for key in ('sargon_sha256','alpha','beta','clip_cp','input_dim','hidden'):
        if info.get(key)!=cfg.get(key):
            raise ValueError('Checkpoint y manifiesto no coinciden: '+key)
    if cfg.get('input_dim')!=781 or cfg.get('hidden')!=64:
        raise ValueError('Arquitectura incompatible')
    if ck.get('selection_criterion')!='min_validation_combined_mae_cp':
        raise ValueError('Se requiere best.pt, no un checkpoint periódico')
    if type(ck.get('epoch')) is not int or not math.isfinite(ck['validation_combined_mae_cp']):
        raise ValueError('Checkpoint sin mejor epoch/MAE verificable')
    target=info.get('run_args',{}).get('epoch',info.get('hyperparameters',{}).get('epoch'))
    if type(target) is not int or target<ck['epoch']:
        raise ValueError('No se identifica el epoch final planificado en el manifiesto')
    # Periodic checkpoints may be pruned, unavailable or from an interrupted
    # plan. The export source is the independently validated best.pt; do not
    # require the final planned recovery checkpoint. Retain target metadata.
    prepared_name=info.get('prepared_dataset')
    prepared=None
    if prepared_name:
        if Path(prepared_name).name!=prepared_name:
            raise ValueError('Ruta de dataset preparado inválida')
        prepared_path=run/prepared_name
        actual=sha256(prepared_path)
        if info.get('prepared_dataset_sha256')!=actual:
            raise ValueError('SHA256 del dataset preparado no coincide')
        prepared=dict(name=prepared_name,sha256=actual,data_sha256=info['data_sha256'])
    return dict(schema=SCHEMA,export_version=EXPORT_VERSION,run=str(run),
                checkpoint_sha256=sha256(run/'best.pt'),manifest_sha256=sha256(run/'manifest.json'),
                epoch=ck['epoch'],final_training_epoch=target,original_validation_mae_cp=float(ck['validation_combined_mae_cp']),
                validation_count=len(info['validation_fen']),prepared_dataset=prepared,
                validation_source='prepared_dataset' if prepared else 'ordered_manifest_fen',
                modes=list(MODES))


def checkpoint_observation(run,target):
    """Diagnostic only: filenames do not establish training process completion."""
    epochs=[]
    for path in run.glob('epoch-*.pt'):
        match=re.fullmatch(r'epoch-(\d+)\.pt',path.name)
        if match and path.is_file():
            epochs.append(int(match.group(1)))
    return dict(planned_final_epoch=target,
                latest_available_periodic_epoch=max(epochs,default=None),
                final_checkpoint_present=(run/f'epoch-{target:06d}.pt').is_file())


def verify_sources(run,plan):
    if (sha256(run/'best.pt')!=plan['checkpoint_sha256'] or
        sha256(run/'manifest.json')!=plan['manifest_sha256']):
        raise RuntimeError('Fuentes cambiaron durante el batch; no usar resultados')


def prepare_plan(out,plan,mon):
    path=out/'plan.json'
    if path.exists():
        if read_json(path)!=plan:
            raise RuntimeError('El checkpoint/dataset/versión cambió; use otro --out, sin mezclar corridas')
    else:
        if mon!=2:
            raise RuntimeError('Falta plan.json; iniciar en MON 2')
        out.mkdir(parents=True,exist_ok=True)
        write_json(path,plan)
    return sha256(path)


def header_for(p,q):
    return HEADER_COMMENT+(generate_header(p) if q is None else generate_quantized_header(p,q))


def save_payload(path,p,q):
    arrays={k:np.asarray(p[k],dtype=np.float32) for k in ('b1','b2','outbias')}
    arrays.update({k:np.asarray(p[k],dtype=np.float64) for k in ('alpha','beta','clip')})
    if q is None:
        arrays.update({name:np.asarray(p[name],dtype=np.float32) for name in DIMS})
    else:
        for name,z in q['layers'].items():
            arrays[name+'_packed']=z['packed']
            arrays[name+'_scale']=z['scale']
    # NPZ contains only the serialized representation, not duplicate dequantized weights.
    np.savez(path,**arrays)


def load_payload(path,mode):
    q=None
    with np.load(path,allow_pickle=False) as z:
        p={k:z[k].copy() for k in ('b1','b2','outbias','alpha','beta','clip')}
        if p['b1'].shape!=(64,) or p['b2'].shape!=(64,) or p['outbias'].shape!=():
            raise ValueError('Sesgos incompatibles')
        for k in ('b1','b2','outbias'):
            if p[k].dtype!=np.dtype('float32') or not np.all(np.isfinite(p[k])):
                raise ValueError('Sesgos no válidos')
        for k in ('alpha','beta','clip'):
            if p[k].shape!=() or p[k].dtype!=np.dtype('float64') or not np.isfinite(p[k]):
                raise ValueError('Calibración no válida')
            p[k]=float(p[k])
        p['outbias']=float(p['outbias'])
        if p['clip']<=0: raise ValueError('Clip incompatible')
        if mode=='fp32':
            for name,(r,c) in DIMS.items():
                a=z[name].copy()
                if a.shape!=((c,) if name=='outw' else (r,c)) or a.dtype!=np.dtype('float32') or not np.all(np.isfinite(a)):
                    raise ValueError('Matriz FP32 incompatible: '+name)
                p[name]=a
        else:
            layers={}
            for name,(r,c) in DIMS.items():
                packed=z[name+'_packed'].copy()
                scale=z[name+'_scale'].copy()
                cols=(c+1)//2 if mode=='int4' else ((c+7)//8 if mode=='bit' else c)
                dtype=np.dtype({'int4':'uint8','bit':'uint8','int8':'int8','int16':'int16'}[mode])
                if packed.shape!=(r,cols) or packed.dtype!=dtype or scale.shape!=(r,) or scale.dtype!=np.dtype('float32'):
                    raise ValueError('Payload cuantizado incompatible: '+name)
                if not np.all(np.isfinite(scale)) or np.any(scale<0) or (mode!='bit' and np.any(scale<=0)):
                    raise ValueError('Escalas inválidas: '+name)
                decoded=unpack_layer(packed,c,mode)
                if mode!='bit':
                    limit={'int4':7,'int8':127,'int16':32767}[mode]
                    if np.any(decoded.astype(np.int32)<-limit) or np.any(decoded.astype(np.int32)>limit):
                        raise ValueError('Código fuera del rango simétrico')
                layers[name]=dict(packed=packed,scale=scale,columns=c)
            q=dict(mode=mode,layers=layers)
    return p,q


def load_candidate(out,mode,plan_hash):
    folder=out/mode
    m=read_json(folder/'candidate.json')
    if m.get('version')!=CANDIDATE_VERSION or m.get('mode')!=mode or m.get('plan_sha256')!=plan_hash:
        raise RuntimeError('Candidato de otro plan: '+mode)
    for key,filename in (('header_sha256','picoBit_residual.h'),('payload_sha256','weights.npz')):
        if m.get(key)!=sha256(folder/filename):
            raise RuntimeError('Candidato modificado: '+mode+'/'+filename)
    p,q=load_payload(folder/'weights.npz',mode)
    # Ensure actual packed NPZ is the source of the actual C header, not just a parallel simulation.
    if (folder/'picoBit_residual.h').read_bytes()!=header_for(p,q).encode('utf-8'):
        raise RuntimeError('Cabecera y payload no reproducen la misma representación: '+mode)
    if m.get('storage')!=storage_info(p,q):
        raise RuntimeError('Tamaño de candidato incompatible: '+mode)
    return p,q,m


def extract_candidate(out,mode,plan_hash,p):
    dest=out/mode
    if dest.exists():
        load_candidate(out,mode,plan_hash)
        print(f'[EXTRACT] {mode.upper()} candidato existente verificado: {dest}',flush=True)
        return
    q=None if mode=='fp32' else quantize_params(p,mode)
    stage=Path(tempfile.mkdtemp(prefix='.'+mode+'-',dir=out))
    try:
        save_payload(stage/'weights.npz',p,q)
        atomic_text(stage/'picoBit_residual.h',header_for(p,q))
        m=dict(version=CANDIDATE_VERSION,mode=mode,plan_sha256=plan_hash,
               payload_sha256=sha256(stage/'weights.npz'),header_sha256=sha256(stage/'picoBit_residual.h'),
               storage=storage_info(p,q),status='unvalidated_candidate')
        write_json(stage/'candidate.json',m)
        # Validate serialized artifacts before publishing, then atomically rename.
        rp,rq=load_payload(stage/'weights.npz',mode)
        if (stage/'picoBit_residual.h').read_bytes()!=header_for(rp,rq).encode('utf-8'):
            raise RuntimeError('Roundtrip payload/cabecera incorrecto')
        os.rename(stage,dest)
        print(f'[EXTRACT] {mode.upper()} pesos={m["storage"]["weight_payload_bytes"]} bytes | {dest}',flush=True)
    finally:
        if stage.exists(): shutil.rmtree(stage)


def validation_dataset(run,ck,info,plan):
    fens=info['validation_fen']
    ids=info['validation_ids']
    sf=info['validation_stockfish_white_cp']
    if not fens or len(ids)!=len(fens) or len(sf)!=len(fens) or len(fens)!=plan['validation_count']:
        raise ValueError('Manifiesto sin validación completa y ordenada')
    if plan['prepared_dataset']:
        d=plan['prepared_dataset']
        recovered=dict(prepared_dataset_sha256=d['sha256'],data_sha256=d['data_sha256'],config=ck['config'])
        cached=read_prepared(run/d['name'],recovered)
        rows=cached['val_rows']
        if (len(rows)!=len(fens) or [r['id'] for r in rows]!=ids or
            [r['fen'] for r in rows]!=fens or [r['sf_cp'] for r in rows]!=sf):
            raise ValueError('Dataset preparado no coincide con el manifiesto (orden/etiquetas)')
        x=cached['xva'].cpu().numpy().copy()
        del cached
    else:
        # Legacy runs: reconstruct exactly the recorded validation order, not a new split.
        if ck['config']['sargon_sha256']!=sha256(Path(__file__).with_name('sargon.py')):
            raise ValueError('sargon.py cambió; no se puede reproducir la validación histórica')
        boards=[chess.Board(fen) for fen in fens]
        x=np.stack([fen_to_features(b) for b in boards]).astype(np.float32)
        rows=[dict(id=id_,fen=fen,sf_cp=label,sargon=evaluate_sargon(b))
              for id_,fen,label,b in zip(ids,fens,sf,boards)]
    if x.shape!=(len(rows),INPUT_DIM) or x.dtype!=np.dtype('float32') or not np.all((x==0)|(x==1)):
        raise ValueError('Matriz de validación inválida')
    if not np.all(np.isfinite(np.asarray([r['sf_cp'] for r in rows],dtype=np.float64))) or not np.all(np.isfinite(np.asarray([r['sargon'] for r in rows],dtype=np.float64))):
        raise ValueError('Etiquetas de validación inválidas')
    return x,rows


def compare(out,plan,plan_hash,ck,info,model,tolerance,run):
    x,rows=validation_dataset(run,ck,info,plan)
    cfg=ck['config']; batch=int(info.get('run_args',{}).get('batch',128))
    print(f'[COMPARE] {len(rows)} muestras de validación originales | source={plan["validation_source"]}',flush=True)
    ref=predict_np(model,x,'cpu',batch)
    baseline=measures(rows,ref,cfg['alpha'],cfg['beta'],cfg['clip_cp'])
    base=float(baseline['sargon_plus_nnue']['mae_cp']); recorded=plan['original_validation_mae_cp']
    if not math.isfinite(base) or abs(base-recorded)>tolerance:
        raise RuntimeError(f'No se reproduce la línea de base: registrado={recorded:.9f} cp '
                           f'recalculado={base:.9f} cp tolerancia={tolerance:.9f} cp')
    results=[]; fp32_pred=None
    # Compare exclusively the stored candidates, never re-quantize best.pt in MON 7.
    for mode in MODES:
        p,q,m=load_candidate(out,mode,plan_hash)
        if any(p[k]!=cfg[v] for k,v in (('alpha','alpha'),('beta','beta'),('clip','clip_cp'))):
            raise RuntimeError('Calibración del candidato difiere del checkpoint')
        t0=time.perf_counter()
        pred=infer_fp32(x,p) if q is None else infer_quantized(x,p,q)
        elapsed=time.perf_counter()-t0
        diff=error_stats(ref,pred)
        if mode=='fp32':
            if diff['max_abs_residual_cp']>0.05:
                raise RuntimeError('Error de plegado FP32 >0.05 cp; comparación inválida')
            fp32_pred=pred.copy()
        quantization_drift=error_stats(fp32_pred,pred)
        metric=measures(rows,pred,p['alpha'],p['beta'],p['clip'])['sargon_plus_nnue']
        mae=float(metric['mae_cp'])
        if not math.isfinite(mae): raise RuntimeError('MAE no finito: '+mode)
        result=dict(mode=mode,validation_mae_cp=mae,validation_rmse_cp=metric['rmse_cp'],
                    delta_mae_vs_recomputed_fp32_cp=mae-base,delta_mae_vs_recorded_cp=mae-recorded,
                    delta_mae_pct=None if base==0 else 100*(mae-base)/base,
                    residual_drift_mae_cp=diff['mae_residual_cp'],
                    residual_drift_rmse_cp=diff['rmse_residual_cp'],
                    residual_drift_p95_cp=diff['p95_abs_residual_cp'],
                    residual_drift_max_cp=diff['max_abs_residual_cp'],
                    quantization_drift_mae_cp=quantization_drift['mae_residual_cp'],
                    quantization_drift_max_cp=quantization_drift['max_abs_residual_cp'],
                    weight_payload_bytes=m['storage']['weight_payload_bytes'],
                    total_parameter_bytes=m['storage']['total_parameter_bytes'],
                    python_inference_seconds=elapsed,
                    header_sha256=m['header_sha256'],payload_sha256=m['payload_sha256'])
        results.append(result)
        print(f'[COMPARE] {mode.upper():5} MAE={mae:.6f}cp ΔMAE={mae-base:+.6f}cp '
              f'alteración={diff["mae_residual_cp"]:.6f}cp pesos={result["weight_payload_bytes"]} B',flush=True)
    # Additional delta relative to the FP32 exported header isolates quantization (BN fold is shared).
    export_base=results[0]['validation_mae_cp']
    for r in results:
        r['delta_mae_vs_exported_fp32_cp']=r['validation_mae_cp']-export_base
    report=dict(schema=SCHEMA,plan_sha256=plan_hash,checkpoint_epoch=plan['epoch'],
                validation_count=len(rows),validation_source=plan['validation_source'],
                batch_version=BATCH_VERSION,training_checkpoint_observation=checkpoint_observation(run,plan['final_training_epoch']),
                original_validation_mae_cp=recorded,recomputed_master_mae_cp=base,
                exported_fp32_mae_cp=export_base,baseline_delta_cp=base-recorded,
                baseline_tolerance_cp=tolerance,
                sargon_mae_cp=baseline['sargon_cal']['mae_cp'],results=results,
                note='Stored exported payloads evaluated by Python reference, not compiled motor; no automatic promotion.')
    # A concurrent improvement to best.pt must not publish an obsolete report.
    verify_sources(run,plan)
    write_json(out/'comparison.json',report)
    buf=io.StringIO(newline='')
    keys=['mode','validation_mae_cp','delta_mae_vs_exported_fp32_cp','delta_mae_vs_recorded_cp',
          'delta_mae_vs_recomputed_fp32_cp','delta_mae_pct','validation_rmse_cp',
          'residual_drift_mae_cp','residual_drift_rmse_cp','residual_drift_p95_cp','residual_drift_max_cp',
          'quantization_drift_mae_cp','quantization_drift_max_cp',
          'weight_payload_bytes','total_parameter_bytes','python_inference_seconds']
    writer=csv.DictWriter(buf,fieldnames=keys,extrasaction='ignore',delimiter=';')
    writer.writeheader(); writer.writerows(results)
    atomic_text(out/'comparison.csv',buf.getvalue())
    print(f'\nBaseline registrado={recorded:.6f} cp | FP32 maestro={base:.6f} cp | FP32 exportado={export_base:.6f} cp')
    print(f'{"FORMATO":<8} {"MAE CP":>13} {"DELTA ORIGINAL":>16} {"DELTA FP32":>13} {"PESOS B":>10}')
    for r in results:
        print(f'{r["mode"].upper():<8} {r["validation_mae_cp"]:13.6f} '
              f'{r["delta_mae_vs_recorded_cp"]:+16.6f} {r["delta_mae_vs_exported_fp32_cp"]:+13.6f} '
              f'{r["weight_payload_bytes"]:10d}')
    print(f'Informe: {out/"comparison.json"} | {out/"comparison.csv"}',flush=True)


def main(argv=None):
    ap=argparse.ArgumentParser(description=f'picoBit quantization batch v{BATCH_VERSION}: MON 2-6 exportaciones, MON 7 comparación')
    ap.add_argument('--run',required=True,help='Directorio de la corrida con best.pt y manifest.json; detener entrenamiento antes de exportar')
    ap.add_argument('--out',default=None,help='Directorio nuevo de experimento (default RUN/quantization)')
    ap.add_argument('--mon',type=int,default=2,choices=range(2,8))
    ap.add_argument('--to',type=int,default=7,choices=range(2,8))
    ap.add_argument('--baseline-tolerance',type=float,default=0.01,help='Tolerancia absoluta en cp para reproducir MAE registrado')
    a=ap.parse_args(argv)
    if a.mon>a.to or not math.isfinite(a.baseline_tolerance) or a.baseline_tolerance<=0:
        ap.error('--mon <= --to; tolerancia positiva finita')
    run=Path(a.run).resolve()
    out=Path(a.out).resolve() if a.out else run/'quantization'
    if out==run or out in run.parents:
        ap.error('--out debe ser un directorio separado de la corrida original')
    # Bind loaded tensors to the exact file hashes, also guarding a concurrent replacement.
    before=sha256(run/'best.pt'); manifest_before=sha256(run/'manifest.json')
    model,ck=checkpoint_read(run/'best.pt')
    info=read_json(run/'manifest.json')
    plan=source_plan(run,ck,info)
    if (plan['checkpoint_sha256'],plan['manifest_sha256'])!=(before,manifest_before):
        raise RuntimeError('Checkpoint o manifiesto cambió durante la lectura; detener entrenamiento y repetir')
    observation=checkpoint_observation(run,plan['final_training_epoch'])
    print(f'[BEST] epoch={plan["epoch"]} MAE original={plan["original_validation_mae_cp"]:.9f} cp '
          f'| objetivo={observation["planned_final_epoch"]} '
          f'| último checkpoint disponible={observation["latest_available_periodic_epoch"]}',flush=True)
    if not observation['final_checkpoint_present']:
        print('[INFO] Checkpoint periódico final no disponible; se usa best.pt validado. '
              'No se presupone que el entrenamiento esté activo o incompleto.',flush=True)
    plan_hash=prepare_plan(out,plan,a.mon)
    p=derive_params(model,ck) if a.mon<=6 else None
    for mon in range(a.mon,a.to+1):
        name=MODES[mon-2].upper() if mon<=6 else 'COMPARACIÓN VALIDACIÓN'
        print(f'\nMON={mon}/7 START {name}',flush=True)
        if mon<=6: extract_candidate(out,MODES[mon-2],plan_hash,p)
        else: compare(out,plan,plan_hash,ck,info,model,a.baseline_tolerance,run)
        print(f'MON={mon}/7 OK {name}',flush=True)
    verify_sources(run,plan)
    return 0


if __name__=='__main__': raise SystemExit(main())
