"""pc.py MAXSCORE [ADDR...]: same-file callees (stub_) as pure or const functions: GCC finds that out for a callee defined earlier in the file. N= workers."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
from en import sc
F=re.compile(r'static (?!void __)([^;{}()]*?)__attribute__\(\(noinline(,pure|,const)?\)\) (stub_\w+)')
def parts(t): return list(F.finditer(t))
def st(t,m,k): return t[:m.start()]+'static '+m[1]+'__attribute__((noinline'+k+')) '+m[3]+t[m.end():]
def var(t):
    P=parts(t)
    if len(P)>1:
        for k in (',pure',',const'):
            x=t
            for m in reversed(P): x=st(x,m,k)
            if x!=t: yield x
    for m in P[:12]:
        for k in ('',',pure',',const'):
            if (m[2] or '')!=k: yield st(t,m,k)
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
