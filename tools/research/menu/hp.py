"""hp.py MAX [ADDR...]: event handlers `int fn(S* s, void*, D1* d, X* y, X2* x)` that start with the virtual call s->v60(): which arguments that call passes on (none, or `a, d`, or `a, d, y`),
and whether s, d and x are derived-class pointers (a derived pointer passed as its base gets a second register copy). All combinations. A pointer passed on in the first virtual call
is used without `clrldi` in all later calls."""
import sys,re,os,itertools; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
SG=re.compile(r'extern "C" (\w+) (fn_\w+)\((\w+)\* s, (\w+\*?)( \w+)?, (\w+)\* d((?:, [\w ]+\*?(?: \w+)?)*)\) \{')
def variants(t):
    m=None
    for m in SG.finditer(t): pass
    if not m or 's->v60()' not in t or 'virtual V2* v60();' not in t: return
    ar=[x.strip() for x in m[7].split(',')[1:]]
    k=m.start(); hd=t[:k]; body=t[m.end():]
    ys=re.match(r'(\w+)\* (\w+)$',ar[0]) if ar else None
    xs=re.match(r'(\w+)\* (\w+)$',ar[1]) if len(ar)>1 else None
    C=[('','')]+[('void*, D*','a9_, d'),('void*, D1*','a9_, d')]
    if ys: C+=[('void*, D*, void*','a9_, d, '+ys[2]),('void*, D1*, void*','a9_, d, '+ys[2])]
    if ys and xs: C+=[('void*, D*, void*, void*','a9_, d, %s, %s'%(ys[2],xs[2])),('void*, D1*, void*, void*','a9_, d, %s, %s'%(ys[2],xs[2]))]
    ex='struct S9_ : %s { }; '%m[3]
    if xs: ex+='struct X9_ : %s { }; '%xs[1]
    for (va,vc),sp,dp,xp in itertools.product(C,(m[3],'S9_'),('D','D1'),(xs[1],'X9_') if xs else (None,)):
        h=re.sub(r'\A((?:[ \t]*(?://|#)[^\n]*\n|\n)*)',r'\1struct D; struct D1; ',hd).replace('virtual V2* v60();','virtual V2* v60(%s);'%va)
        a2=list(ar)
        if xs: a2[1]='%s* %s'%(xp,xs[2])
        yield h+ex+'extern "C" %s %s(%s* s, %s a9_, %s* d%s) {'%(m[1],m[2],sp,m[4],dp,''.join(', '+x for x in a2))+body.replace('s->v60()','s->v60(%s)'%vc)
def one(J):
    a,p=J; t=open(p).read(); b0=sc(t); b=(b0,t)
    if b0==0: return a,b0,b0
    for v in variants(t):
        z=sc(v)
        if z<b[0]-1e-6: b=(z,v)
        if z==0: break
    if b[0]<b0:
        open('build/heron/uk/%s.cpp'%a,'w').write(b[1])
        if b[0]==0: open('build/try/ti/done/%s.cpp'%a,'w').write(b[1])
    return a,b0,b[0]
if __name__=='__main__':
    mx=float(sys.argv[1]); W=sys.argv[2:]
    if not W: W=[f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp') and 'v60()' in open('build/heron/uk/'+f).read()]
    J=[(a,'build/heron/uk/%s.cpp'%a) for a in W if os.path.exists('build/heron/uk/%s.cpp'%a) and not os.path.exists('build/try/ti/done/%s.cpp'%a)]
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y in P.imap_unordered(one,J):
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,flush=True)
    print('ALLDONE')
