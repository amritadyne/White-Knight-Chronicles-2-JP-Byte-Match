"""bps.py MAXSCORE [ADDR...]: byte members as bool first, then every single statement of each run of plain stores at every position of the run (and left out), greedily. N= workers."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary, bo
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
ST=r'(?:(?:\*\([^;{}()]*(?:\([^;{}()]*\)[^;{}()]*)*\)|[\w@]+(?:->|\.)[\w.>\-]+(?:\[\w+\])?(?:\.\w+)?) = (?:[^;{}()=]|\((?:[^;{}()]|\([^;{}()]*\))*\))*;\s*|__builtin_memset\([^;{}]*\);\s*)'
RUN=re.compile(ST+'{3,}')
def runs(t):
    i=t.find('extern "C"'); return [m for m in RUN.finditer(t,max(i,0))]
def one(J):
    a,p=J; t=open(p).read(); b0=sc(t)
    if b0 in (0,9.0): return a,b0,b0
    i0=t.find('#include "wkc2.h"'); x=t.replace('typedef u8 FLT;','typedef bool FLT;')
    for m in reversed(list(bo.ins(x,i0))):
        if m[1] in ('u8','FLT') and '[' not in m[2]: x=x[:m.start()]+'bool '+m[2]+';'+x[m.end():]
    if x==t: return a,b0,b0
    t=x; b=sc(t)
    if b>b0+.25: return a,b0,b0
    for rnd in range(6):
        n=b; bx=None
        for m in runs(t):
            L=re.findall(ST,m[0]); L=[x.strip() for x in L]
            if len(L)>40: continue
            seen=set()
            for i in range(len(L)):
                r=L[:i]+L[i+1:]
                for j in range(len(r)+1):
                    v=' '.join(r[:j]+[L[i]]+r[j:])+' '
                    if v in seen or j==i: continue
                    seen.add(v); x=t[:m.start()]+v+t[m.end():]; z=sc(x)
                    if z<n-1e-6: n=z; bx=x
                    if z==0: break
                if n==0: break
            if n==0: break
        if bx is None: break
        t=bx; b=n
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(t)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(t)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split(); p='build/heron/uk/%s.cpp'%f[1]
        if float(os.environ.get('LO','0'))<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]):
            q=p if os.path.exists(p) else f[3]
            if runs(open(q).read()): J.append((f[1],q))
    for w in W:
        if w not in [j[0] for j in J] and os.path.exists('build/heron/uk/%s.cpp'%w): J.append((w,'build/heron/uk/%s.cpp'%w))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
