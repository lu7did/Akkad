"""Compare both models on the same held-out token stream and export best for deployment."""
from train import *

def main():
    a=add_train_args(parser('Validate original Chimera and best Kraken; export only Kraken assets')).parse_args(); ensure_args(a); ensure_dirs(); p=plan(a); orig,meta,_=original_assets(); a.device=device_for(a.device)
    prep=require_stage('kraken_prepare',p); tr=require_stage('kraken_train',p)
    if tr['config']!=config(a,prep): raise RuntimeError('Validation config differs from trained run')
    val=TokenBlocks(check_meta(prep['inputs']['val']),prep['tokens']['val']); best=check_meta(tr['inputs']['best'])
    base,ck=load_model(orig,a.device); del ck; base_loss=evaluate(base,val,a.batch,a.device,a.dtype,'Chimera validate'); del base
    model,ck=load_model(best,a.device); best_loss=evaluate(model,val,a.batch,a.device,a.dtype,'Kraken best validate');
    if ck['epoch']!=tr['best_epoch'] or ck['kraken_config']!=tr['config']: raise RuntimeError('Best checkpoint mismatch')
    # Immutable original stays in assets/chimera; no automatic Nurse promotion.
    out=ASSETS/'kraken.pt'; weights=save_pt(out,dict(model={k:v.detach().cpu() for k,v in model.state_dict().items()},model_args=EXPECTED_CONFIG,epoch=ck['epoch'],parent_weights=WEIGHTS_SHA,kind='kraken-finetune')); del ck,model
    atomic_copy(meta,ASSETS/'meta.pkl'); meta_info=metadata(ASSETS/'meta.pkl');
    if meta_info['sha256']!=META_SHA: raise RuntimeError('Vocabulary copy differs')
    manifest=dict(kind='kraken-finetune',revision=REVISION,model_blob=MODEL_BLOB,parent_weights=WEIGHTS_SHA,best_epoch=tr['best_epoch'],files={'kraken.pt':weights,'meta.pkl':meta_info})
    atomic_json(ASSETS/'manifest.json',manifest); original_assets()
    stage_manifest('kraken_validation',p,{'weights':weights,'meta':meta_info,'best':tr['inputs']['best']},{'config':tr['config'],'best_epoch':tr['best_epoch'],'chimera_loss':base_loss,'kraken_loss':best_loss,'delta_loss':best_loss-base_loss,'loss_improved':best_loss<base_loss,'note':'held-out mixed LM loss, not ELO or independent assessment of original Chimera; BK follows; no automatic promotion'})
    print(f'Chimera={base_loss:.6f} Kraken={best_loss:.6f} delta={best_loss-base_loss:+.6f}',flush=True)
if __name__=='__main__': main()
