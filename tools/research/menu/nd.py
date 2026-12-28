"""nd.py MAXSCORE [ADDR...]: Fern's nmb.py (each side of every comparison and commutative operation named or
swapped) and deadst.py (dead statements shift GCC's value numbering) on this side's near misses.
For operand and compare order differences. MODE=n|d (default both)."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
src=open('/tmp/claude-0/nmb.py').read(); ns={'re':re}; exec(src[src.index('PR={'):src.index('def go(')],ns); ops,forms=ns['ops'],ns['forms']
src=open('/tmp/claude-0/deadst.py').read(); ns2={'re':re,'os':os}; exec(src[src.index('def spots('):src.index('def one(')],ns2); spots=ns2['spots']; KIND=ns2['KIND']
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def hd(t): return max(t.rfind('fn_@A('),t.rfind('D_@A::D_@A('),0)
def nv(t):
    b=hd(t); o=[]
    for l,r,A,s,B in ops(t,b,len(t)):
        for f in forms(A,s,B): o.append(t[:l]+f+t[r:])
    return o[:400]
def dv(t):
    h='extern int zz_dead, zz_dead2;\n'; j=t.index('\n',t.rindex('#include'))+1 if '#include' in t else 0; b=hd(t)
    sp=[x for x in spots(t,'') if x>=b][:30]
    return [t[:j]+h+t[j:x]+' '+' '.join([k]*c)+t[x:] for k in KIND for c in (1,2,3,5) for x in sp]
def one(j):
    a,p,m=j; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b,m
    for _ in range(2):
        n=b
        for x in (nv if m=='n' else dv)(best):
            z=sc(x)
            if z<n-1e-6: n=z; bx=x
            if z==0: break
        if n<b: b=n; best=bx
        else: break
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b,m
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split()
        if float(os.environ.get('LO','0'))<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]):
            for m in os.environ.get('MODE','nd'): J.append((f[1],f[3],m))
    J.sort(key=lambda j:j[2]!='n')
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f %s'%r,flush=True)
    print('done',len(J))
