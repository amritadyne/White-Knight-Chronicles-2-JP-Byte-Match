# bw.py FILE...: hand-written drafts: one-bit fields read through small inline functions; keeps improvements
import re,sys,os; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
D=['inline bool Bx(int v) { return v; }','inline int Bx(int v) { return v; }','inline bool Bx(bool v) { return v; }','inline bool Bx(u8 v) { return v; }']
def g(f):
    a=os.path.basename(f)[:8]
    if os.path.exists('build/try/ti/done/%s.cpp'%a): return
    s=vary.resolve(open(f).read()); N=set(re.findall(r'(?:u64|u32|bool|u8|u16|int) (\w+):1;',s))
    if not N: return
    z0=z=vary.score(s)[0]; best=s; i=s.index('extern "C" {\n') if 'extern "C" {\n' in s else s.index('#include "wkc2.h"')+18
    rx=re.compile(r'\b\w+(?:(?:->|\.)\w+(?:\[\w+\])?)*(?:->|\.)(?:%s)\b(?!\s*[|&^+-]?=[^=])(?!\()'%'|'.join(map(re.escape,N)))
    M=[m.span() for m in rx.finditer(s,i)]
    if not M: return
    S=[M]+([[m] for m in M] if len(M)>1 else [])
    for d in D:
        for u in (0,1):
            for mm in S:
                t=s
                for p,q in reversed(mm): t=t[:p]+'Bx('+t[p:q]+')'+t[q:]
                j=s.index('#include "wkc2.h"')+18
                t=t[:j]+d+'\n'+t[j:]
                if u:
                    t2=re.sub(r'\bu32 (\w+):',r'u64 \1:',t)
                    if t2==t: continue
                    t=t2
                y=vary.score(t)[0]
                if y<z: z,best=y,t
    if z<z0:
        o='build/try/ti/done/' if z==0 else 'build/menu/uh/'
        open(o+a+'.cpp','w').write(best); print(a,z0,z,'bw',flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(lambda f:g(f),sys.argv[1:]))
