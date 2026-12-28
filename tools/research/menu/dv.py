"""dv.py MAX [ADDR...]: menu drafts whose parameter is `D1* d` (derived) with `D* e = d;`: for every callee choose whether it takes the derived pointer d or the base copy e. Singles, pairs, all."""
import sys,re,os,itertools; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def prep(t):
    i=t.rfind('extern "C" int fn_'); k=t.rfind('extern "C" void fn_'); 
    m=None
    for m in re.finditer(r'(?:extern "C" )?\w+\*? fn_[0-9a-f]{8}\(([^;{}]*)\) \{',t): pass
    if not m: return None
    par=m[1]; q=re.search(r'\b(D1?)\* (\w+)',par)
    if not q or 'struct D1' not in t: return None
    n=q[2]; head=t[:m.start()]; sig=t[m.start():m.end()]; body=t[m.end():]
    sig=re.sub(r'\bD1?\* '+n+r'\b','D1* '+n,sig)
    x=re.search(r'\bD\* (\w+) = '+n+r';',body); 
    if x: e=x[1]
    else: e='e_'; body=' D* e_ = %s;'%n+body
    cs=[]
    for c in dict.fromkeys(re.findall(r'\b((?:fn|stub)_[0-9a-f]{8})\(',body)):
        if re.search(r'\b'+c+r'\([^()]*\bD1?\*',head) and re.search(r'\b'+c+r'\((?:[^(),;]+, )?(?:'+n+'|'+e+r')\b',body): cs.append(c)
    return head,sig,body,n,e,cs
def mk(p,ch):
    head,sig,body,n,e,cs=p
    for c,v in zip(cs,ch):
        head=re.sub(r'(\b'+c+r'\([^()]*?\b)D1?\*',lambda m:m[1]+('D1*' if v else 'D*'),head)
        body=re.sub(r'(\b'+c+r'\((?:[^(),;]+, )?)(?:'+n+'|'+e+r')\b',lambda m:m[1]+(n if v else e),body)
    return head+sig+body
def one(J):
    a,p=J; t=open(p).read(); b0=sc(t); P=prep(t)
    if b0==0 or not P or not P[5]: return a,b0,b0,0
    n=len(P[5]); S={}
    def f(c):
        if c not in S: S[c]=sc(mk(P,c))
        return S[c]
    if n<=5: L=list(itertools.product((0,1),repeat=n))
    else: L=[(0,)*n,(1,)*n]+[tuple(int(i==j) for i in range(n)) for j in range(n)]+[tuple(int(i!=j) for i in range(n)) for j in range(n)]
    b=min(L,key=f)
    while f(b)>0:
        N=[tuple(v^(i==j or i==k) for i,v in enumerate(b)) for j in range(n) for k in range(j,n)]
        c=min(N,key=f)
        if f(c)<f(b)-1e-6: b=c
        else: break
    z=f(b)
    if z<b0-1e-6:
        x=mk(P,b); open('build/heron/uk/%s.cpp'%a,'w').write(x)
        if z==0: open('build/try/ti/done/%s.cpp'%a,'w').write(x)
    return a,b0,min(z,b0),n
if __name__=='__main__':
    mx=float(sys.argv[1]); W=sys.argv[2:]; J=[]
    if not W: W=[f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp') and 'struct D1' in open('build/heron/uk/'+f).read()]
    for a in W:
        if os.path.exists('build/try/ti/done/%s.cpp'%a) or not os.path.exists('build/heron/uk/%s.cpp'%a): continue
        J.append((a,'build/heron/uk/%s.cpp'%a))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y,n in P.imap_unordered(one,J):
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,n,flush=True)
    print('ALLDONE')
