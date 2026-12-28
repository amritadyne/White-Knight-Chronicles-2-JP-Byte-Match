import bat,os,itertools,re,sys,random,time
from swd import *
from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00c38a88');t0=time.time()
SG=[('T* d','T* nx = d; '),('T* const d0','T* d = d0; T* nx = d; '),('T* const d0','T* d = d0; T* nx = d0; '),('T* nx','T* d = nx; '),('T* const nx0','T* d = nx0; T* nx = nx0; '),('void* d0','T* d = (T*)d0; T* nx = d; '),('T* d','const T* nx0 = d; T* nx = (T*)nx0; ')]
IT=['for (; a != b; a++, d++) construct(d, *a);','while (a != b) { construct(d, *a); ++d; ++a; }']
CT=['for (; nx != d; nx++) destroy1(nx);','destroy(nx, d);','destroyx(nx, d);','for (; nx != d; ++nx) nx->~T();','for (T* q = nx; q != d; ++q) destroy1(q);']
U=['(T* a, T* b, '+p+') { '+h+'try { '+t+' } catch (...) { '+c+' throw; } return d; }' for (p,h) in SG for t in IT for c in CT]
UN=['(T* p, u32 n, const T& v) { T* a = p; try { for (; 0 < n; --n, ++a) construct(a, v); } catch (...) { %s throw; } }'%c.replace('nx','p').replace(', d)',', a)').replace('!= d;','!= a;') for c in CT]+['(T* a, u32 n, const T& v) { T* nx = a; try { for (; 0 < n; --n, ++a) construct(a, v); } catch (...) { %s throw; } }'%c.replace(', d)',', a)').replace('!= d;','!= a;') for c in CT]
J=[];rnd=random.Random(int(sys.argv[1]))
B=[]
for f0 in ('vs2_4','vqb_g','vq_g18'):
    s=open(S+'/%s.cpp'%f0).read(); i=s.index('::insert_n(It w'); h,b=s[:i],s[i:]
    calls=re.findall(r'ucopy\(',b); assert len(calls)==4,(f0,len(calls))
    for k in range(4): b=re.sub(r'\bucopy\(','uc%d('%k,b,count=1)
    u0=re.search(r'  GV_AI static T\* ucopy(\(.*)',h)[1]; n0=re.search(r'  GV_AI static void ufilln(\(.*)',h)
    B.append((f0,h,b,u0,n0[1]))
def mk(x):
    f0,us,un=x; _,h,b,u0,n0=B[f0]
    dec=''.join('  GV_AI static T* uc%d%s\n'%(k,u0 if us[k] is None else U[us[k]]) for k in range(4))
    h=h.replace('  GV_AI static void ufilln'+n0,'  GV_AI static void ufilln'+(n0 if un is None else UN[un])); assert '  GV_AI static T* ufill(' in h
    if 'void destroyx(' not in h: h=h.replace('  GV_AI static T* ufill(','  GV_AI static void destroyx(T* a, T* b) { for (; a != b; ++a) a->~T(); }\n  GV_AI static T* ufill(',1)
    return h.replace('  GV_AI static T* ufill(',dec+'  GV_AI static T* ufill(',1)+b
def ev(t):
    n,x=t; r=compf('8insert_nE',n,mk(x),['-O2']); return (bat.sc(T,r[1])+2*abs(len(r[1])-533) if r!='x' else 9999),x
P=ThreadPool(4); best={}
for f0 in range(3):
    L=[(f0,(None,)*4,None)]+[(f0,tuple(u if q==k else None for q in range(4)),None) for k in range(4) for u in range(len(U))]+[(f0,(None,)*4,u) for u in range(len(UN))]
    R=P.map(ev,list(enumerate(L))); print(B[f0][0],R[0][0],sorted(R,key=lambda x:x[0])[:4]); best[f0]=min(R,key=lambda x:x[0])
bb=min(best.values(),key=lambda x:x[0]); 
print(ERR[:1],time.time()-t0)
cur=dict(best); bo=bb[0]
while time.time()-t0<float(sys.argv[2]) and bo:
    L=[]
    for _ in range(12):
        f0=rnd.randrange(3); _,(f,us,un)=cur[f0]; us=list(us)
        for k in range(rnd.choice((1,2,3))):
            q=rnd.randrange(5)
            if q==4: un=rnd.choice([None]+list(range(len(UN))))
            else: us[q]=rnd.choice([None]+list(range(len(U))))
        L.append((f0,tuple(us),un))
    for sc,x in P.map(ev,list(enumerate(L))):
        if sc<=cur[x[0]][0]:
            if sc<cur[x[0]][0]: print(sc,x,flush=True)
            cur[x[0]]=(sc,x)
            if sc<=bo: bo=sc; open(S+'/vp9.cpp','w').write(mk(x))
print([(c[0]) for c in cur.values()])
