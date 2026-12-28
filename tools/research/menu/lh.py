"""lh.py MAX [ADDR...]: menu drafts: a small handle struct `LH { D* d; u32 w; }` filled from the parameter at the top; for each callee choose whether it takes the parameter/base copy or the handle's members (hill climb: singles, all, then pairs)."""
import sys,re,os,itertools; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def prep(t):
    m=None
    for m in re.finditer(r'(?:extern "C" )?\w+\*? fn_[0-9a-f]{8}\(([^;{}]*)\) \{',t): pass
    if not m or 'struct LH' in t: return None
    q=re.search(r'\b(D1?)\* (\w+)',m[1])
    if not q: return None
    n=q[2]; head,sig,body=t[:m.start()],t[m.start():m.end()],t[m.end():]
    w=re.search(r'\bu32 (\w+) = '+n+r'->w;',body)
    if not w: return None
    x=re.search(r'\bD\* (\w+) = '+n+';',body); ns=n+('|'+x[1] if x else '')
    cs=[]
    for c in re.finditer(r'\b((?:fn|stub)_[0-9a-f]{8})\(((?:[^(),;]+, )?)('+ns+r')\b(, '+w[1]+r'\b)?',body):
        if c[1] not in cs: cs.append(c[1])
    return head,sig,body,n,ns,w,cs,('D1' if 'struct D1' in head else 'D')
def mk(p,ch,ty,pos,one):
    head,sig,body,n,ns,w,cs,_=p
    for c,v in zip(cs,ch):
        if v: body=re.sub(r'\b('+c+r'\((?:[^(),;]+, )?)(?:'+ns+r')\b(, '+w[1]+r'\b)?',lambda m:m[1]+'l_.d'+(', l_.w' if m[2] and v==1 else m[2] or ''),body)
    d=w[0]
    k={0:d+' LH l_; l_.d = %s; l_.w = %s;'%(n,w[1]),1:' LH l_; l_.d = %s; '%n+d+' l_.w = %s;'%w[1]}[pos]
    body=body.replace(d,k,1)
    return head+'struct LH { %s* d; u32 w; };\n'%ty+sig+body
def one(J):
    a,p=J; t=open(p).read(); b0=sc(t); P=prep(t)
    if b0==0 or not P or not P[6]: return a,b0,b0,0
    n=len(P[6]); S={}
    def f(k):
        if k not in S: S[k]=sc(mk(P,*k,1))
        return S[k]
    G=[]
    for ty in dict.fromkeys(('D',P[7])):
        for pos in (0,1):
            U=[(1,)*n,(0,)*n]+[tuple(int(i==j) for i in range(n)) for j in range(n)]+[tuple(int(i!=j) for i in range(n)) for j in range(n)]
            U+=[tuple(int(i<j) for i in range(n)) for j in range(1,n)]+[tuple(int(i>=j) for i in range(n)) for j in range(1,n)]
            G+=[(u,ty,pos) for u in dict.fromkeys(U)]
    b=min(G,key=f)
    while f(b)>0:
        N=[(b[0][:j]+(v,)+b[0][j+1:],b[1],b[2]) for j in range(n) for v in (0,1,2) if v!=b[0][j]]
        if n<9: N+=[(tuple(1-min(v,1) if i in(j,k) else v for i,v in enumerate(b[0])),b[1],b[2]) for j in range(n) for k in range(j+1,n)]
        c=min(N,key=f)
        if f(c)<f(b)-1e-6: b=c
        else: break
    z=f(b)
    if z<b0-1e-6:
        x=mk(P,*b,1); open('build/heron/uk/%s.cpp'%a,'w').write(x)
        if z==0: open('build/try/ti/done/%s.cpp'%a,'w').write(x)
    return a,b0,min(z,b0),n
if __name__=='__main__':
    mx=float(sys.argv[1]); W=sys.argv[2:]; J=[]
    if not W: W=[f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp') and re.search(r'struct D1?\b',open('build/heron/uk/'+f).read())]
    for a in W:
        if os.path.exists('build/try/ti/done/%s.cpp'%a) or not os.path.exists('build/heron/uk/%s.cpp'%a): continue
        J.append((a,'build/heron/uk/%s.cpp'%a))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y,n in P.imap_unordered(one,J):
            if y<x: print('+' if y else 'EXACT',a,round(x,3),'->',round(y,3),n,flush=True)
    print('ALLDONE')
