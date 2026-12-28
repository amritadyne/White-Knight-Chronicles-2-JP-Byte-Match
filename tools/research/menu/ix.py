"""ix.py OUTDIR LIST: array indexing written as integer arithmetic. `s->a[i]` gives
`add rX,s,i` with the member offset in the load; `*(T*)(i * 4 + (u32)p)` turns the
operands round or keeps the array address in a register (001c23c0, 0092c8c0)."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
A=re.compile(r'(?<![\w.>&*])((?:\w+(?:->|\.))*\w+)\[(\w+(?:\+\+)?)\]')
B=re.compile(r'\((char\*)\)(\w+) \+ (\w+) \* (\d+)')
def forms(m):
    x,i=m.group(1),m.group(2); r=['(*(__typeof__(&%s[0]))(%s * sizeof(%s[0]) + (u32)&%s[0]))'%(x,i,x,x),'(*(__typeof__(&%s[0]))((u32)&%s[0] + %s * sizeof(%s[0])))'%(x,x,i,x),'(*(&%s[0] + %s))'%(x,i)]
    if '->' in x:
        p,f=x.rsplit('->',1); r.append('((__typeof__(&*%s))(%s * sizeof(%s[0]) + (u32)%s))->%s[0]'%(p,i,x,p,f)); r.append('((__typeof__(&*%s))((u32)%s + %s * sizeof(%s[0])))->%s[0]'%(p,p,i,x,f))
    return r
def one(a):
    p=None
    for d in ('uh','uk'):
        q='build/heron/%s/%s.cpp'%(d,a)
        if os.path.exists(q): p=q; break
    if not p: return a,None,None,''
    s=open(p).read(); b=b0=sc(s)
    if b>=9 or b==0: return a,b,b,''
    k=s.rfind('\nint fn_@A'); k=max(k,s.find('fn_@A('),s.find('D_@A::'),0); done=[]; best=s
    def nd(t): 
        k=max(t.find('fn_@A('),t.find('D_@A::'),0); return k
    n=0; ms=list(A.finditer(s,nd(s)))
    keys=[]
    for m in ms:
        if (m.group(1),m.group(2)) not in keys: keys.append((m.group(1),m.group(2)))
    for key in keys[:8]:
        cand=[]
        for j in range(5):
            def f(m):
                if (m.group(1),m.group(2))!=key: return m.group(0)
                r=forms(m); return r[j] if j<len(r) else m.group(0)
            h=nd(best); t=best[:h]+A.sub(f,best[h:])
            if t!=best: cand.append((sc(t),j,t))
        if cand:
            z,j,t=min(cand)
            if z<b-1e-6: b=z; best=t; done.append('%s[%s]:%d'%(key+(j,)))
        if b==0: break
    if b>0:
        h=nd(best); t=best[:h]+B.sub(lambda m:'%s * %s + (u32)%s'%(m.group(3),m.group(4),m.group(2)),best[h:])
        if t!=best:
            z=sc(t)
            if z<b-1e-6: b=z; best=t; done.append('lift')
    if b<b0:
        os.makedirs(OUT,exist_ok=True); open(OUT+'/'+a+'.cpp','w').write(best)
        if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
        open(p,'w').write(best)
    return a,b0,b,' '.join(done)
if __name__=='__main__':
    OUT=sys.argv[1]; L=open(sys.argv[2]).read().split()
    with Pool(int(os.environ.get('N','3'))) as P:
        for r in P.imap_unordered(one,L):
            if r[1] is None: continue
            print(*r,'EXACT' if r[2]==0 and r[1]>0 else ('better' if r[2]<r[1] else ''),flush=True)
