"""dz.py MAXSCORE [ADDR...]: store order with stores written twice (a constructor's zeros followed by a reset that sets them again).
Random walks over each run of 3 or more plain stores: move one, write one twice, drop a copy. TRY= tries per run (600), N= workers."""
import sys,re,os,random; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
LV=r'\*?\(?[A-Za-z_](?:->|[^;{}=!<>?,])*?'
RUN=re.compile(r'(?<=[;{}] )(?:%s=(?!=)[^;{}]*?; ?){3,}'%LV)
TRY=int(os.environ.get('TRY','600'))
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def split(t): return [x.strip()+';' for x in t.split(';') if x.strip()]
def decl(x): return re.match(r'(?:const |unsigned |static )*\w+[\s*&]+\w+\s*=',x) is not None
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t; R=random.Random(int(a,16))
    if b in (0,9.0): return a,b,b
    st=max(t.rfind('extern "C" {\n'),t.find('fn_@A('),t.find('D_@A::D_@A('),0)
    n=len([1 for _ in RUN.finditer(t,st)]); 
    for k in range(min(n,3)):
        M=[(m.start(),m.end()) for m in RUN.finditer(best,max(best.rfind('extern "C" {\n'),0))]
        if k>=len(M): break
        s,e=M[k]; L0=split(best[s:e]); fix=[x for x in L0 if decl(x)]; L=[x for x in L0 if not decl(x)]
        if len(L)<3 or len(L)>24 or any('++' in x or '(' in x and re.search(r'\w\(',x) for x in L): continue
        if fix and L0[:len(fix)]!=fix: continue
        cur=L[:]; cb=b; seen=set(); stale=0
        for i in range(TRY):
            z=cur[:]
            for _ in range(R.choice((1,1,2,3))):
                r=R.random()
                if r<.55: x=z.pop(R.randrange(len(z))); z.insert(R.randrange(len(z)+1),x)
                elif r<.85 and len(z)<len(L)+5: z.insert(R.randrange(len(z)+1),R.choice(L))
                else:
                    D=[j for j in range(len(z)) if z.count(z[j])>1]
                    if D: z.pop(R.choice(D))
            q=tuple(z)
            if q in seen: continue
            seen.add(q); v=best[:s]+' '.join(fix+z)+' '+best[e:]; c=sc(v)
            if c<=cb+(0.0 if R.random()<.9 else .03): cur=z; cb=c
            if c<b-1e-6: b=c; bz=v; stale=0
            else: stale+=1
            if b==0 or stale>TRY*.6: break
            if stale and stale%120==0: cur=L[:]; cb=9
        if b<b0 and 'bz' in locals(): 
            best=bz; 
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split(); p='build/heron/uk/%s.cpp'%f[1]
        if 0<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]):
            p=f[3] if not os.environ.get('UK') or not os.path.exists(p) else p
            if RUN.search(open(p).read()): J.append((f[1],p))
    for a in W-{j[0] for j in J}:
        p='build/heron/uk/%s.cpp'%a
        if os.path.exists(p) and not os.path.exists('build/try/ti/done/%s.cpp'%a): J.append((a,p))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
