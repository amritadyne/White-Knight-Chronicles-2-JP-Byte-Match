"""vp.py MAX [ADDR...]: vec_all_gt(X, zero) and friends -> the scalar compare vec_extract(X, n) > 0 (GCC makes `vcmpgtfp.` of it and lays the blocks out as the original)."""
import sys,os,re
exec(open('build/heron/vs.py').read().split("\nif __name__=='__main__'")[0])
OP={'gt':'>','ge':'>=','lt':'<','le':'<=','eq':'=='}
def args(s):
    r=[];d=0;k=0
    for i,ch in enumerate(s):
        if ch in '({[': d+=1
        elif ch in ')}]': d-=1
        elif ch==',' and d==0: r.append(s[k:i].strip()); k=i+1
    r.append(s[k:].strip()); return r
def lit(x):
    m=re.fullmatch(r'VF4\(([^()]*)\)|\(+(?:vf4_?|vector float)\)\s*\{\s*([^,{}]*)(?:,[^{}]*)?\}\)*',x)
    return (m[1] or m[2]) if m else None
def psites(t):
    r=[]
    for m in re.finditer(r'\bvec_(all|any)_(gt|ge|lt|le|eq|ngt|nge|nlt|nle)\(',t):
        e=ends(t,m.end()-1)
        if e is None: continue
        A=args(t[m.end():e])
        if len(A)!=2: continue
        op=m[2]; neg=False
        if op.startswith('n') : op=op[1:]; neg=True
        if (m[1]=='any')!=neg: pass
        out=[]
        for mode in (0,1):
            v=[]
            for x in A:
                l=lit(x)
                if l is not None: v.append(l); continue
                q=re.match(r'vec_splat\(',x)
                if q and ends(x,q.end()-1)==len(x)-1:
                    B=args(x[q.end():-1]); v.append('vec_extract(%s, %s)'%(B[0],B[1]) if mode==0 else 'vec_extract(%s, 0)'%x)
                else: v.append('vec_extract(%s, 0)'%x)
            o='%s %s %s'%(v[0],OP[op],v[1])
            out.append('(!(%s))'%o if neg else '(%s)'%o)
        r.append((m.start(),e+1,out))
    return r
def one(j):
    a,p=j; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    S=psites(t); c=[]
    for mode in (0,1):
        v=t
        for x,y,o in sorted(S,reverse=True): v=v[:x]+o[mode]+v[y:]
        c.append(v)
        S2=[z for z in sites(v)]
        inner=[x for x in S2 if not any(y is not x and y[0]<x[0] and x[1]<=y[1] for y in S2)]
        c.append(rep(v,inner))
    for x,y,o in S[:6]: c+=[t[:x]+o[0]+t[y:],t[:x]+o[1]+t[y:]]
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
            p='build/heron/uk/%s.cpp'%f[1]; p=p if os.path.exists(p) else f[3]
            if re.search(r'vec_(all|any)_',open(p).read()): J.append((f[1],p))
    with Pool(int(os.environ.get('N','3'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
