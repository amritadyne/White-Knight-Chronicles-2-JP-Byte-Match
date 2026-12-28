"""vs.py MAX [ADDR...]: vec_extract(X, N) -> vec_extract(vec_splat(X, N), 0) (the fold leaves the source register), one at a time and all."""
import sys,os,re
exec(open('build/heron/sig.py').read().split("if __name__")[0])
def ends(s,i):
    d=0
    for k in range(i,len(s)):
        if s[k]=='(': d+=1
        elif s[k]==')':
            d-=1
            if d==0: return k
def sites(t):
    r=[]
    for m in re.finditer(r'\bvec_extract\(',t):
        e=ends(t,m.end()-1)
        if e is None: continue
        a=t[m.end():e]; k=a.rfind(',')
        if k<0 or a.lstrip().startswith('vec_splat'): continue
        r.append((m.start(),e+1,a[:k],a[k+1:].strip()))
    return r
def rep(t,S):
    for b,e,x,n in sorted(S,reverse=True): 
        t=t[:b]+('vec_extract(vec_splat(%s, %s), 0)'%(x,n) if n.isdigit() else 'vec_extract(vec_splat(%s, 0), 0)'%x)+t[e:]
    return t
def one(j):
    a,p=j; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    # unions u.v = X; u.f[0]
    c=[]
    S=sites(t)
    if S:
        inner=[x for x in S if not any(y is not x and y[0]<x[0] and x[1]<=y[1] for y in S)]
        c.append(rep(t,inner)); c+=[rep(t,[x]) for x in S[:6]]
    u=re.sub(r'(union \{ (?:V4|vf4|vf4_|VV|vf) q; float r\[4\]; \} u; u\.q = )q(; return u\.r\[0\])',r'\1vec_splat(q, 0)\2',t)
    if u!=t: c.append(u)
    for v in c:
        z=sc(v)
        if z<b-1e-6: b=z; best=v
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split()
        if 0<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]):
            p='build/heron/uk/%s.cpp'%f[1]; p=f[3]
            s=open(p).read()
            if 'vec_extract(' in s or re.search(r'u\.q = q; return u\.r\[0\]',s): J.append((f[1],p))
    with Pool(int(os.environ.get('N','3'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
