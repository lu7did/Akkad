from kraken_common import *
def main():
    p=parser('Verify immutable Chimera and Kraken training dependencies'); p.add_argument('--device',default='xpu'); a=p.parse_args(); ensure_dirs(); plan(a)
    import chess, numpy, torch
    from backend import device_for
    original_assets(); bar=Progress('Preflight runtime',3,'checks')
    device=device_for(a.device); x=torch.ones((2,2),device=device); assert (x@x).sum().item()==8; bar.update(1,force=True)
    if not shutil.which('cargo'): raise RuntimeError('Cargo missing; install Rust toolchain separately')
    bar.update(2,force=True); bar.done(); print('Python',sys.version,'torch',torch.__version__,'device',device,'free GiB',round(shutil.disk_usage(DATA).free/2**30,1))
if __name__=='__main__': main()
