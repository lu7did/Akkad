from kraken_common import *
import urllib.request, urllib.error, urllib.parse, base64

class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected=super().redirect_request(req,fp,code,msg,headers,newurl)
        if redirected and urllib.parse.urlsplit(req.full_url).netloc!=urllib.parse.urlsplit(newurl).netloc:
            redirected.remove_header("Authorization")
        return redirected

OPENER=urllib.request.build_opener(SafeRedirect())

def request(url,headers=None):
    return OPENER.open(urllib.request.Request(url,headers={'User-Agent':'Akkad-Kraken/0.1.32','Accept-Encoding':'identity',**(headers or {})}),timeout=120)
def fetch_json(url):
    with request(url) as r: return json.load(r)
def download(url,path,*,size=None,sha=None,headers=None):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True); manifest=path.with_suffix(path.suffix+'.download.json')
    if path.exists() and manifest.exists():
        m=read_json(manifest)
        if m['url']!=url or (sha and m['sha256']!=sha): raise RuntimeError('Cached file has a different source: '+str(path))
        check_meta(m); return m
    if path.exists():
        if sha and (size is None or path.stat().st_size==size) and digest(path)==sha:
            m=metadata(path,sha); m['url']=url; atomic_json(manifest,m); return m
        raise RuntimeError('Unverified existing file: '+str(path)+'; move it aside or use explicit local binpack')
    tmp=path.with_suffix(path.suffix+'.part'); n=0; h=hashlib.sha256()
    with request(url,headers) as r:
        length=r.headers.get('Content-Length'); total=size if size is not None else int(length) if length else None
        if total is None or total<=0: raise RuntimeError('Remote length unavailable; cannot verify complete download or estimate ETA')
        if length and int(length)!=total: raise RuntimeError('Unexpected remote content length')
        if shutil.disk_usage(path.parent).free<total: raise RuntimeError('Insufficient disk space for '+str(path))
        bar=Progress('Download '+path.name,total,'bytes')
        with tmp.open('wb') as f:
            while True:
                b=r.read(1024*1024)
                if not b: break
                n+=len(b); h.update(b); f.write(b)
                if n<total: bar.update(n)
    if n!=total or sha and h.hexdigest()!=sha: raise RuntimeError('Incomplete or corrupt download: '+str(path))
    tmp.replace(path); m=metadata(path,h.hexdigest()); m['url']=url; atomic_json(manifest,m); bar.done(); return m

def hf_tree(repo):
    info=fetch_json('https://huggingface.co/api/datasets/'+repo); revision=info['sha']
    tree=fetch_json('https://huggingface.co/api/datasets/'+repo+'/tree/'+revision+'?limit=1000')
    return revision,{x['path']:x for x in tree if x.get('type')=='file'}

def hf_file(repo,name,dest,tree=None):
    # Reuse previously pinned source without network; otherwise pin current commit.
    dest=Path(dest); side=dest.with_suffix(dest.suffix+'.download.json')
    if dest.exists() and side.exists():
        m=read_json(side)
        if not m['url'].startswith('https://huggingface.co/datasets/'+repo+'/resolve/') or not m['url'].endswith('/'+name): raise RuntimeError('Unexpected cached HF origin')
        check_meta(m); return m
    revision,items=tree or hf_tree(repo)
    item=items[name]; size=int(item['size']); sha=item.get('lfs',{}).get('oid'); sha=sha.removeprefix('sha256:') if sha else None
    return download('https://huggingface.co/datasets/'+repo+'/resolve/'+revision+'/'+name,dest,size=size,sha=sha)
