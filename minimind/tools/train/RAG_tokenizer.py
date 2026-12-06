"""Generate the fixed 160-token Hugging Face RAG tokenizer."""
import argparse
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from RAG_policy import build_tokenizer,load_tokenizer,DEFAULT_TOKENIZER,VERSION

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--out',default=str(DEFAULT_TOKENIZER)); p.add_argument('--version',action='version',version=VERSION)
    a=p.parse_args(); path=Path(a.out).resolve(); path.mkdir(parents=True,exist_ok=True)
    tok=build_tokenizer(); tok.save_pretrained(str(path)); load_tokenizer(path)
    print(f'RAG tokenizer: {path} | vocab={len(tok)} | context=256')
if __name__=='__main__': main()
