#!/usr/bin/env python3
"""Install the pinned original nanoGPT and exact Chimera checkpoint; no training/pip."""
import argparse, json, math, shutil, sys, tempfile, urllib.request, zipfile
from pathlib import Path, PurePosixPath
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src'))
from backend import (ASSETS,UPSTREAM,REVISION,MODEL_BLOB,META_BLOB,META_SHA,WEIGHTS,WEIGHTS_SHA,
                     WEIGHTS_SIZE,NanoGPT,device_for,git_blob,sha256,vocab)

URL='https://codeload.github.com/karpathy/nanoGPT/zip/'+REVISION
HF='https://huggingface.co/ethanjtang/KinGPT/resolve/main/'

def request(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Akkad-NanoGPT/0.1.28','Accept-Encoding':'identity'}),timeout=120)

def atomic_json(path,data):
    tmp=path.with_suffix(path.suffix+'.part'); tmp.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8'); tmp.replace(path)

def download(path,url,expected=None,size=None):
    def verify(p):
        if size is not None and p.stat().st_size!=size: raise ValueError('size mismatch: '+str(p))
        if expected is not None and sha256(p)!=expected: raise ValueError('SHA256 mismatch: '+str(p))
    if path.is_file(): verify(path); print('Verified existing '+str(path)); return
    path.parent.mkdir(parents=True,exist_ok=True); tmp=path.with_suffix(path.suffix+'.part')
    n=0; last=-1
    with request(url) as r,tmp.open('wb') as f:
        while True:
            chunk=r.read(1024*1024)
            if not chunk: break
            f.write(chunk); n+=len(chunk)
            if size is not None:
                percent=int(100*n/size)
                if percent//5!=last: print(f'Download {path.name} {n}/{size} {percent}%',flush=True); last=percent//5
    verify(tmp); tmp.replace(path)

def verify_upstream(path):
    if git_blob((path/'model.py').read_bytes())!=MODEL_BLOB: raise ValueError('nanoGPT model.py differs from pinned original')
    for name in ('train.py','sample.py','configurator.py','LICENSE','README.md'):
        if not (path/name).is_file(): raise ValueError('incomplete nanoGPT snapshot: '+name)

def install_upstream():
    if UPSTREAM.exists():
        verify_upstream(UPSTREAM); print('Verified existing nanoGPT snapshot'); return
    with tempfile.TemporaryDirectory(prefix='nanogpt-',dir=UPSTREAM.parent) as td:
        base=Path(td); zpath=base/'upstream.zip'; download(zpath,URL)
        stage=base/'stage'; stage.mkdir()
        with zipfile.ZipFile(zpath) as z:
            if z.testzip() is not None: raise ValueError('corrupt nanoGPT archive')
            for member in z.infolist():
                parts=PurePosixPath(member.filename).parts
                if not parts or parts[0]!='nanoGPT-'+REVISION or any(p in ('.','..') or '\\' in p or ':' in p for p in parts): raise ValueError('unexpected ZIP member: '+member.filename)
                if len(parts)==1: continue
                target=stage.joinpath(*parts[1:])
                if member.is_dir(): target.mkdir(parents=True,exist_ok=True)
                else:
                    target.parent.mkdir(parents=True,exist_ok=True)
                    with z.open(member) as f,target.open('wb') as out: shutil.copyfileobj(f,out)
        verify_upstream(stage); stage.rename(UPSTREAM)
    print('Installed nanoGPT '+REVISION)

def install_assets():
    ASSETS.mkdir(parents=True,exist_ok=True)
    for name,expected,size in ((WEIGHTS,WEIGHTS_SHA,WEIGHTS_SIZE),('meta.pkl',META_SHA,633)):
        download(ASSETS/name,HF+name,expected,size)
    if git_blob((ASSETS/'meta.pkl').read_bytes())!=META_BLOB: raise ValueError('unexpected vocabulary blob')
    vocab(ASSETS/'meta.pkl')
    atomic_json(ASSETS/'manifest.json',{'revision':REVISION,'model_blob':MODEL_BLOB,'source':HF,'files':{n:{'sha256':sha256(ASSETS/n),'size':(ASSETS/n).stat().st_size} for n in (WEIGHTS,'meta.pkl')}})

def validate(device):
    model=NanoGPT(ASSETS,device,8)
    ref=json.loads((ROOT/'etc/reference.json').read_text(encoding='utf-8'))
    results=[]
    for row in ref['contracts']:
        values=model.scores(row['fen'],row['moves']); expected=row['scores']
        error=max(abs(values[m]-expected[m]) for m in values)
        rank=sorted(values,key=lambda m:(-values[m],m)); expected_rank=sorted(expected,key=lambda m:(-expected[m],m))
        results.append({'fen':row['fen'],'scores':values,'reference_scores':expected,'max_abs_error':error,'same_rank':rank==expected_rank})
        print(f'Contract {len(results)} max_abs_error={error:.8g} same_rank={rank==expected_rank}',flush=True)
    passed=all(math.isfinite(r['max_abs_error']) and r['max_abs_error']<=.001 and r['same_rank'] for r in results)
    atomic_json(ROOT/'data/setup_validation.json',{'complete':True,'passed':passed,'signature':model.signature,'parameters':model.params,'tolerance':.001,'contracts':results})
    if not passed: raise RuntimeError('Chimera equivalence failed; inspect data/setup_validation.json')
    print('Setup validated: '+str(model.params)+' parameters; original KinGPT reference reproduced.')

def main():
    p=argparse.ArgumentParser();p.add_argument('--device',default='xpu');a=p.parse_args()
    import torch,chess
    device=device_for(a.device); x=torch.ones((2,2),device=device)
    if (x@x).sum().item()!=8: raise RuntimeError('device preflight failed')
    print(json.dumps({'python':sys.version,'executable':sys.executable,'torch':torch.__version__,'chess':chess.__version__,'device':device}),flush=True)
    install_upstream(); install_assets(); validate(device)
if __name__=='__main__': main()
