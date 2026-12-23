import sys,os
sys.argv=['x']
from randperm import *
import randperm as R_, permute as P
from common import *
import struct
o=Original();F=load_functions()
def run(a,d,show=None):
    r=compile_texts(d,{k:P.flags_at(a) for k in d}); best=None
    for k,q in r.items():
        if isinstance(q,str) or q is None: print(k,'ERR',(q or '')[:200]); continue
        ob=Object(q)
        for n,sec,st,sz in ob.functions():
            if n==f'.fn_{a:08x}':
                s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); v=0 if s[2] else s[0]
                print(k,v,sz)
                if best is None or v<best[0]: best=(v,k)
    open(f'build/try/ke/best_{a:08x}.cpp','w').write(d[best[1]]); return best
