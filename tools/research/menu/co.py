"""co.py MAX [ADDR...]: for drafts scoring at most MAX, try `const` on each extern global (a const global's loads may pass any store, and are not repeated after calls).
All singles, all of them together, then greedy. Drafts in build/heron/uk, exact ones go to build/try/ti/done."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
R=re.compile(r'\bextern (?!"C")([^;{}()]*?\bg_[^;{}()]*);')
def split(t):
    def f(m):
        d=m[1]; k=re.match(r'((?:const )?(?:struct |unsigned |signed )?\w+)\s*(.*)$',d,re.S)
        if not k: return m[0]
        return ' '.join('extern %s %s;'%(k[1],x.strip()) for x in k[2].split(','))
    return R.sub(f,t)
def tog(t,on):
    n=[-1]
    def f(m):
        n[0]+=1
        if n[0] not in on: return m[0]
        d=m[1]
        k=re.match(r'(.*\*)\s*(const )?\s*(\w+.*)$',d,re.S)
        if k: return 'extern %s%s;'%(k[1]+' ' if k[2] else k[1]+' const ',k[3])
        return 'extern '+(d[6:] if d.startswith('const ') else 'const '+d)+';'
    return R.sub(f,t)
def one(J):
    a,p=J; t=split(open(p).read()); b0=sc(open(p).read()); n=len(R.findall(t))
    if b0==0 or not n: return a,b0,b0
    S={}
    def f(on):
        if on not in S: S[on]=sc(tog(t,on))
        return S[on]
    L=[frozenset(),frozenset(range(n))]+[frozenset([i]) for i in range(n)]
    b=min(L,key=f)
    while f(b)>0:
        c=min((b^{i} for i in range(n)),key=f)
        if f(c)<f(b)-1e-6: b=c
        else: break
    z=f(b)
    if z<b0-1e-6:
        x=tog(t,b); open('build/heron/uk/%s.cpp'%a,'w').write(x)
        if z==0: open('build/try/ti/done/%s.cpp'%a,'w').write(x)
    return a,b0,min(z,b0)
if __name__=='__main__':
    mx=float(sys.argv[1]); W=sys.argv[2:]
    if not W: W=[f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp')]
    J=[(a,'build/heron/uk/%s.cpp'%a) for a in W if os.path.exists('build/heron/uk/%s.cpp'%a) and not os.path.exists('build/try/ti/done/%s.cpp'%a)]
    if not sys.argv[2:] and os.path.exists('/tmp/claude-0/allsc.txt'):
        D={}
        for l in open('/tmp/claude-0/allsc.txt'):
            q=l.split()
            for i,x in enumerate(q):
                if re.fullmatch('[0-9a-f]{8}',x):
                    for y in q[:i]+q[i+1:]:
                        try: D[x]=float(y); break
                        except ValueError: pass
        J=[j for j in J if D.get(j[0],0)<=mx]
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y in P.imap_unordered(one,J):
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,flush=True)
    print('ALLDONE')
