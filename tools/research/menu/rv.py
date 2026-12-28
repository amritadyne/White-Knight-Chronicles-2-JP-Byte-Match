"""rv.py MAX [ADDR...]: extern callees declared `void f(..)` whose result is dropped: try int (moves `mr r3`/`lwz r3` one place, and the argument order). All, then each, then greedily."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def var(t):
    i=t.find('#include "wkc2.h"'); L=list(dict.fromkeys(re.findall(r'\bvoid (fn_[0-9a-f]{8})\(',t[i:]))); L=[f for f in L if t.count(f+'(')>1]
    M=list(dict.fromkeys(re.findall(r'\b(?:int|void ?\*|bool|u32|u8) (fn_[0-9a-f]{8})\(',t[i:]))); M=[f for f in M if re.search(r'[;{}] '+f+r'\(',t[i:])]
    out=[]
    x=t
    for f in L: x=re.sub(r'\bvoid '+f+r'\(','int '+f+'(',x)
    if len(L)>1: out.append(x)
    out+=[re.sub(r'\bvoid '+f+r'\(','int '+f+'(',t) for f in L]
    out+=[re.sub(r'\b(?:int|void ?\*|bool|u32|u8) '+f+r'\(','void '+f+'(',t) for f in M if not re.search(r'[^;{} ] ?'+f+r'\(|return '+f+r'\(|\) '+f,re.sub(r'\b(?:int|void ?\*|bool|u32|u8) '+f+r'\(','',t))]
    return out[:40]
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for r in range(8):
        n=b
        for x in var(best):
            z=sc(x)
            if z<n-1e-6: n=z; bx=x
            if z==0: break
        if n<b: b=n; best=bx
        else: break
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=sys.argv[2:]; J=[]
    if not W: W=[f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp')]
    for a in W:
        if os.path.exists('build/try/ti/done/%s.cpp'%a): continue
        for p in ('build/heron/uk/%s.cpp'%a,'build/heron/uh/%s.cpp'%a):
            if os.path.exists(p): J.append((a,p)); break
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y in P.imap_unordered(one,J):
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,flush=True)
    print('ALLDONE')
