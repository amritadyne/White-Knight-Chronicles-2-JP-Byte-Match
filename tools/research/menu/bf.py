"""bf.py MAXSCORE [ADDR...]: one-bit bit-fields as bool / u32 / int, one at a time and all together. N= workers."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
from en import sc
F=re.compile(r'(?<=[;{] )(u64|u32|int|u16|u8|bool|unsigned) ([^;{}()=]*?\w*\s?:\s?\d+[^;{}()=]*);')
def parts(t):
    i0=t.find('#include "wkc2.h"'); out=[]
    for m in F.finditer(t,i0):
        for f in m[2].split(', '):
            q=re.match(r'(\w*)\s?:\s?(\d+)$',f.strip())
            if q and q[1] and q[2]=='1': out.append((m.start(),f.strip()))
    return out
def ch(t,pos,f,T):
    m=F.match(t,pos)
    # lookbehind holds at pos
    L=[x.strip() for x in m[2].split(',')]; j=L.index(f); D=''
    if L[:j]: D+=m[1]+' '+', '.join(L[:j])+'; '
    D+=T+' '+f+'; '
    if L[j+1:]: D+=m[1]+' '+', '.join(L[j+1:])+'; '
    return t[:m.start()]+D.strip()+t[m.end():]
def var(t):
    P=parts(t)
    for T in ('bool','u32','u64'):
        x=t
        for p,f in reversed(P):
            m=F.match(x,p)
            if m and m[1]!=T and m[1]!='u64': x=ch(x,p,f,T)
        if x!=t: yield x
    if len(P)>1:
        for p,f in P[:12]:
            m=F.match(t,p)
            for T in ('bool','u32'):
                if m[1]!=T: yield ch(t,p,f,T)
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for r in range(3):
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
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split(); p='build/heron/uk/%s.cpp'%f[1]
        if float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]):
            q=p if os.path.exists(p) else f[3]
            if parts(open(q).read()): J.append((f[1],q))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
