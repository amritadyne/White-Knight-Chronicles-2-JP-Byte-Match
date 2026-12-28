"""cd.py MAX [ADDR...]: like dv.py, but the second pointer is a downcast: `D2* e = (D2*)d;` with `struct D2 : D1 { };`. GCC keeps it as a raw register copy (`mr r21,r29`)
and extends it again at every call. For every callee: does it take d or e. Singles, pairs, all; the declaration at the start of the body or before the first `if (x->b & 2)`."""
import sys,re,os,itertools; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def prep(t,late,dt,pt):
    m=None
    for m in re.finditer(r'(?:extern "C" )?\w+\*? fn_[0-9a-f]{8}\(([^;{}]*)\) \{',t): pass
    if not m: return None
    q=re.search(r'\b(D[12]?)\* (\w+)',m[1])
    if not q or 'struct D1' not in t: return None
    n=q[2]; head=t[:m.start()]; sig=t[m.start():m.end()]; body=t[m.end():]
    if 'struct D2' not in head: head=re.sub(r'(struct D1 : D \{[^}]*\};)',r'\1 struct D2 : D1 { };',head,count=1)
    sig=re.sub(r'\bD[12]?\* '+n+r'\b',pt+'* '+n,sig)
    x=re.search(r'\bD[12]?\* (\w+) = [^;]*\b'+n+r';',body)
    e='e'
    if x: e=x[1]; body=body.replace(x[0],'',1)
    else:
        e='e_'
    dl=' %s* %s = (%s*)%s; '%(dt,e,dt,n)
    if late:
        i=body.find('if (x->b & 2)')
        if i<0: return None
        body=body[:i]+dl+body[i:]
        if re.search(r'\b'+e+r'\b',body[:i]): body=re.sub(r'\b'+e+r'\b',n,body[:i])+body[i:]
    else: body=dl+body
    cs=[c for c in dict.fromkeys(re.findall(r'\b((?:fn|stub)_[0-9a-f]{8})\(',body))
        if re.search(r'\b'+c+r'\((?:[^(),;]+, )?(?:\(D[12]?\*\))?(?:'+n+'|'+e+r')\b',body)]
    return head,sig,body,n,e,cs
def mk(p,ch):
    head,sig,body,n,e,cs=p
    for c,v in zip(cs,ch):
        body=re.sub(r'(\b'+c+r'\((?:[^(),;]+, )?)(?:\(D[12]?\*\))?(?:'+n+'|'+e+r')\b',lambda m:m[1]+(e if v else n),body)
    return head+sig+body
def one(J):
    a,p=J; t=open(p).read(); b0=sc(t); B=(b0,t)
    if b0==0: return a,b0,b0
    for late,dt,pt in ((0,'D2','D1'),(1,'D2','D1'),(0,'D1','D')):
        P=prep(t,late,dt,pt)
        if not P or not P[5]: continue
        n=len(P[5]); S={}
        def f(c):
            if c not in S: S[c]=sc(mk(P,c))
            return S[c]
        L=list(itertools.product((0,1),repeat=n)) if n<=5 else [(0,)*n,(1,)*n]+[tuple(int(i==j) for i in range(n)) for j in range(n)]+[tuple(int(i!=j) for i in range(n)) for j in range(n)]
        b=min(L,key=f)
        while f(b)>0:
            c=min((tuple(v^(i==j or i==k) for i,v in enumerate(b)) for j in range(n) for k in range(j,n)),key=f)
            if f(c)<f(b)-1e-6: b=c
            else: break
        if f(b)<B[0]-1e-6: B=(f(b),mk(P,b))
        if B[0]==0: break
    if B[0]<b0:
        open('build/heron/uk/%s.cpp'%a,'w').write(B[1])
        if B[0]==0: open('build/try/ti/done/%s.cpp'%a,'w').write(B[1])
    return a,b0,B[0]
if __name__=='__main__':
    mx=float(sys.argv[1]); W=sys.argv[2:]
    if not W: W=[f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp') and 'struct D1' in open('build/heron/uk/'+f).read()]
    J=[(a,'build/heron/uk/%s.cpp'%a) for a in W if os.path.exists('build/heron/uk/%s.cpp'%a) and not os.path.exists('build/try/ti/done/%s.cpp'%a)]
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y in P.imap_unordered(one,J):
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,flush=True)
    print('ALLDONE')
