"""su.py MAXSCORE [ADDR...]: two structs of one size and member count become one type (same alias set). N= workers."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
from en import sc
F=re.compile(r'struct (\w+) \{([^{}()]*)\};')
SZ={'u8':1,'s8':1,'char':1,'bool':1,'u16':2,'s16':2,'short':2,'u32':4,'int':4,'float':4,'s32':4,'u64':8,'s64':8,'__SIZE_TYPE__':4}
def size(b):
    n=0
    for d in b.split(';'):
        d=d.strip()
        if not d: continue
        if ':' in d: return None
        m=re.match(r'(?:const )?(\w+)\s*(.*)$',d)
        if not m: return None
        for v in m[2].split(','):
            w=4 if '*' in v else SZ.get(m[1])
            if not w: return None
            for k in re.findall(r'\[(\d+)\]',v): w*=int(k)
            n=(n+min(w,4)-1)//min(w,4)*min(w,4)+w if '[' not in v else n+w
    return n
def mem(b): return [re.sub(r'\[.*','',re.findall(r'(\w+)(?:\[\d+\])*$',v.strip())[0]) for d in b.split(';') if d.strip() for v in d.split(',') if re.findall(r'(\w+)(?:\[\d+\])*$',v.strip())]
def parts(t):
    L=[(m,size(m[2])) for m in F.finditer(t,t.find('#include "wkc2.h"'))]
    return [(a,b) for a,n in L for b,k in L if a is not b and n and n==k and n>=8 and n<=64]
def var(t):
    for a,b in parts(t):
        # drop b, use a's type under b's name; rename b's members to a's when the counts agree
        A,B=mem(a[2]),mem(b[2])
        if len(A)!=len(B) and set(A)!=set(B): continue
        if a.start()<b.start(): x=t[:b.start()]+'typedef %s %s;'%(a[1],b[1])+t[b.end():]
        else: x=t[:b.start()]+a[0]+' typedef %s %s;'%(a[1],b[1])+t[b.end():a.start()]+t[a.end():]
        yield x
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
