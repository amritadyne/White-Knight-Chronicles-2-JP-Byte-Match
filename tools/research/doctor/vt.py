"""variants(addr, {name: source}) compiles, scores (0 = byte match) and keeps the best as build/doctor/ADDR.best.cpp"""
import sys; sys.path[:0]=['tools/research/doctor','tools','tools/research']
import logic as L, permute as P, randperm as R
from check import compile_texts, reloc_masks
from common import Object
from pathlib import Path
import re
def score(n,o):
    a=int(n,16); obj=Object(o)
    for f,sec,st,sz in obj.functions():
        if f=='.fn_'+n: return R.score(obj.section_bytes(sec)[st:st+sz],L.asm.O.read(a,L.F[a]),reloc_masks(obj,sec,st,sz))[0],sz
def variants(n,V,show=6,logic=True,flags=None):
    a=int(n,16); res=compile_texts(V,flags or P.flags_at(a)); out=[]
    for k,o in res.items():
        if isinstance(o,str): print(k,'ERROR',' '.join(re.findall(r'error: .*',o)[:2])[:200]); continue
        s=score(n,o)
        if s: out.append((s[0],k,s[1],o))
        else: print(k,'no function')
    out.sort(key=lambda x:x[:2])
    for s,k,sz,o in out[:show]: print(n,k,'dist',s,'size',sz,'of',L.F[a],'MATCH' if s==0 else '')
    if out:
        s,k,sz,o=out[0]; Path(f'build/doctor/{n}.best.cpp').write_text(V[k],encoding='utf8',newline='\n'); p=f'build/doctor/{n}.best.o'; Path(p).write_bytes(o)
        if logic and s:
            q,x,y,D=L.compare(a,p); print('  same blocks %d/%d (ours %d)'%(q,len(x),len(y)))
            for kind,i,j,l,r in D:
                if kind=='flow': continue
                print('  ',kind,x[i] if i is not None else '',y[j] if j is not None else '')
                for e in l[:4]: print('     -',L.show(e)[:140])
                for e in r[:4]: print('     +',L.show(e)[:140])
    return out
def src(n,best=False): return Path(f'build/doctor/{n}{".best" if best else ""}.cpp').read_text(encoding='utf8')
