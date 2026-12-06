#!/usr/bin/env python3
"""Create and verify the frozen 100-token Hugging Face chess tokenizer."""
import argparse
from pathlib import Path
import tempfile
import shutil
from chess_sft import VERSION,DEFAULT_TOKENIZER,build_tokenizer,verify_tokenizer,load_tokenizer,tokenizer_fingerprint

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',default=str(DEFAULT_TOKENIZER)); p.add_argument('--version',action='version',version=VERSION)
    a=p.parse_args(); out=Path(a.out).resolve()
    if out.exists():
        load_tokenizer(out)
        print(f'Existing tokenizer verified: {out} | vocabulary=100'); return
    out.parent.mkdir(parents=True,exist_ok=True)
    temp=Path(tempfile.mkdtemp(prefix='.tokenizer-',dir=out.parent))
    try:
        tok=build_tokenizer(); verify_tokenizer(tok); tok.save_pretrained(temp); restored=load_tokenizer(temp)
        if tokenizer_fingerprint(tok)!=tokenizer_fingerprint(restored): raise ValueError("tokenizer changed after save/reload")
        temp.rename(out)
    finally:
        if temp.exists(): shutil.rmtree(temp)
    print(f'Tokenizer created and reloaded: {out} | vocabulary=100')
if __name__=='__main__': main()
