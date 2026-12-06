"""Independent UCI launcher for MiniMind-RAG; no Nurse evaluator involved."""
import runpy
import sys
from pathlib import Path


def main():
    root=Path(__file__).resolve().parents[4]/'miniMind'
    play=root/'src/RAG_play.py'
    args=sys.argv[1:]
    def supplied(flag): return any(x==flag or x.startswith(flag+'=') for x in args)
    defaults={'--weights':root/'assets/checkpoints/rag/best.pt','--tokenizer':root/'assets/rag_tokenizer','--configure':root/'etc/retriever.json'}
    for flag,value in defaults.items():
        if not supplied(flag): args.extend([flag,str(value)])
    sys.path.insert(0,str(play.parent)); sys.argv=[str(play),*args]
    runpy.run_path(str(play),run_name='__main__')

if __name__=='__main__': main()
