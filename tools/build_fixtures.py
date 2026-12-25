"""Only synthetic profile/attempt IDs. Create state and cross-language vectors."""
import copy, json, uuid
from content import *
FIX=ROOT/'tests'/'fixtures'
def save(name,x): (FIX/name).write_bytes(canonical(x))
def main():
    FIX.mkdir(exist_ok=True)
    for m in MODES:
        for d in DIFF:
            save(f'generator-{m}-{d}.json',generate(m,d,123456789))
    write_zip(FIX/'invalid-traversal.goodsort',{'manifest.json':b'{}','../escape.json':b'{}'})
    with zipfile.ZipFile(CONTENT/'starter-color.goodsort') as z:entries={n:z.read(n) for n in z.namelist()}
    n=next(n for n in entries if n.startswith('puzzles/'));entries[n]+=b' '
    write_zip(FIX/'invalid-digest.goodsort',entries)
if __name__=='__main__':main()
