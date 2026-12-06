from download_common import *
def main():
    a=parser('Download both original Chimera training corpora and published held-out puzzles').parse_args(); ensure_dirs(); out={}; val={}
    old=DATA/'kraken_chimera_download.json'
    if old.is_file():
        previous=read_json(old)
        if set(previous.get('inputs',{}))=={'woodpecker','beaver'} and previous.get('validation'):
            for m in list(previous['inputs'].values())+list(previous['validation'].values()): check_meta(m)
            stage_manifest('kraken_chimera_download',plan(a),previous['inputs'],{'validation':previous['validation']}); return
    for source,repo,name,count in ORIGINAL:
        tree=hf_tree(repo); out[source]=hf_file(repo,name,RAW/'chimera'/name,tree)
        if source=='woodpecker':
            for filename in sorted(tree[1]):
                if filename.startswith('validation_puzzles_') and filename.endswith('.txt') and '/' not in filename:
                    val[filename]=hf_file(repo,filename,RAW/'chimera'/'validation'/filename,tree)
    if not val: raise RuntimeError('Published held-out puzzle files not found')
    stage_manifest('kraken_chimera_download',plan(a),out,{'validation':val})
if __name__=='__main__': main()
