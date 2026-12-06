#!/usr/bin/env python3
"""Preflight and verified download of frozen KinGPT assets; no pip installs."""
import argparse, base64, hashlib, json, os, sys, tempfile, urllib.request
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_backend import ASSETS, WEIGHTS, MODEL_BLOB, META_BLOB, git_blob, sha256, vocab, device_for
REPO='https://api.github.com/repos/ethanjtang/KinGPT/git/blobs/'
HF='https://huggingface.co/ethanjtang/KinGPT'
API='https://huggingface.co/api/models/ethanjtang/KinGPT?blobs=true'

def request(url): return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Akkad-KinGPT/0.1.27','Accept-Encoding':'identity'}),timeout=60)
def get_json(url):
    with request(url) as r: return json.load(r)
def write_atomic(path,raw):
    tmp=path.with_suffix(path.suffix+'.part'); tmp.write_bytes(raw); tmp.replace(path)
def fetch_blob(path,expected):
    if path.exists():
        if git_blob(path.read_bytes())!=expected: raise ValueError('existing source differs: '+str(path))
        return
    obj=get_json(REPO+expected); raw=base64.b64decode(obj['content'])
    if git_blob(raw)!=expected: raise ValueError('Git blob hash mismatch')
    write_atomic(path,raw)
def download(path,url,expected,size,blob=None):
    def verify(p):
        return p.stat().st_size==size and (sha256(p)==expected if expected else git_blob(p.read_bytes())==blob)
    if path.exists():
        if not verify(path): raise ValueError('existing asset fails published hash; move it aside manually: '+str(path))
        return
    tmp=path.with_suffix(path.suffix+'.part'); n=0; last=-1
    with request(url) as r,tmp.open('wb') as f:
        while True:
            raw=r.read(1024*1024)
            if not raw: break
            f.write(raw); n+=len(raw); percent=int(n*100/max(1,size))
            if percent//5!=last: last=percent//5; print(f'\rDownload {path.name} {n}/{size} {percent}%',end='',flush=True)
    print(flush=True)
    if not verify(tmp): raise ValueError('download hash/size mismatch: '+path.name)
    tmp.replace(path)
def preflight(device):
    import torch,chess
    d=device_for(device); x=torch.ones((2,2),device=d); assert (x@x).sum().item()==8
    print(json.dumps({'python':sys.version,'executable':sys.executable,'torch':torch.__version__,'chess':chess.__version__,'device':d,'xpu_available':hasattr(torch,'xpu') and torch.xpu.is_available()},default=str))
def setup(assets):
    assets.mkdir(parents=True,exist_ok=True); fetch_blob(assets/'model.py',MODEL_BLOB)
    fetch_blob(assets/'LICENSE', 'b6e068c54ea0918e03ed85db8dd8ee31808380f8')
    existing=assets/'manifest.json'
    if existing.exists():
        manifest=json.loads(existing.read_text(encoding='utf-8'))
        if manifest.get('model_blob')!=MODEL_BLOB: raise ValueError('manifest source mismatch')
        for name in (WEIGHTS,'meta.pkl'):
            p=assets/name
            if not p.is_file() or sha256(p)!=manifest['files'][name]['sha256']: raise ValueError('manifest asset mismatch '+name)
        if git_blob((assets/'meta.pkl').read_bytes())!=META_BLOB: raise ValueError('upstream vocabulary mismatch')
        vocab(assets/'meta.pkl'); print('Verified existing frozen assets; no downloads.'); return
    info=get_json(API); rev=info['sha']; files={x['rfilename']:x for x in info['siblings']}; result={}
    for name in (WEIGHTS,'meta.pkl'):
        entry=files[name]; lfs=entry.get('lfs') or {}; expected=lfs.get('sha256'); size=lfs.get('size',entry.get('size')); blob=entry.get('blobId')
        if not isinstance(size,int) or not (expected or (blob and size<100000)): raise ValueError('missing published checksum/size '+name)
        download(assets/name,HF+'/resolve/'+rev+'/'+name,expected,size,blob)
        result[name]={'sha256':sha256(assets/name),'published_sha256':expected,'git_blob':blob,'size':size}
    if git_blob((assets/'meta.pkl').read_bytes())!=META_BLOB: raise ValueError('upstream vocabulary mismatch')
    vocab(assets/'meta.pkl'); write_atomic(existing,json.dumps({'hf_revision':rev,'model_blob':MODEL_BLOB,'files':result},indent=2).encode()); print('Verified assets: '+str(assets))
def main():
    p=argparse.ArgumentParser(); p.add_argument('--assets',type=Path,default=ASSETS); p.add_argument('--device',default='xpu'); p.add_argument('--preflight-only',action='store_true'); a=p.parse_args(); preflight(a.device)
    if not a.preflight_only: setup(a.assets)
if __name__=='__main__': main()
