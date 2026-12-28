import os,itertools,swd,bat,re
from multiprocessing.pool import ThreadPool
S=os.environ['S']; T=bat.target('00bdddbc'); s=open(S+'/h_00bdddbc.cpp').read(); J=[]
cv0=re.search(r'static inline V4 cv.*\n',s)[0]
B={0:'D->f[0] = A->f[0]; D->f[1] = A->f[1]; D->f[2] = A->f[2];',1:'D->set(A->f[0], A->f[1], A->f[2]);',2:'float x = A->f[0], y = A->f[1], z = A->f[2]; D->f[0] = x; D->f[1] = y; D->f[2] = z;',3:'D->set2(A->f[0], A->f[1], A->f[2]);',4:'*(V3*)D = *(const V3*)A;'}
for ht in ('u32','unsigned long long'):
  for bi,b in B.items():
    for form in range(4):
      for od in (0,1):
        dd='%s hs = (u32)&s; %s hd = (u32)&d;'%(ht,ht)
        if od: dd='%s hd = (u32)&d; %s hs = (u32)&s;'%(ht,ht)
        bb=b.replace('D->','((U*)(u32)hd)->').replace('A->','((U*)(u32)hs)->').replace('*(V3*)D','*(V3*)(u32)hd').replace('*(const V3*)A','*(const V3*)(u32)hs')
        if form==0: c='static inline V4 cv(V4 q) { U s, d; %s s.v = q; %s return d.v; }\n'%(dd,bb)
        if form==1: c='static inline V4 cv(V4 q) { U s, d; s.v = q; %s %s return d.v; }\n'%(dd,bb)
        if form==2: c='static inline void c3(%s hd, %s hs) { %s }\nstatic inline V4 cv(V4 q) { U s, d; s.v = q; c3((u32)&d, (u32)&s); return d.v; }\n'%(ht,ht,bb)
        if form==3: c='static inline void c3(U* D, const U* A) { %s hd = (u32)D; %s hs = (u32)A; %s }\nstatic inline V4 cv(V4 q) { U s, d; s.v = q; c3(&d, &s); return d.v; }\n'%(ht,ht,bb)
        for oh in range(3):
          x=s.replace(cv0,'struct V3 { float x, y, z; };\n'+c)
          if oh: x=x.replace('o->f = ','%s ho = (u32)o; o->f = '%('u32' if oh==1 else 'unsigned long long')).replace('o->a','((Out*)(u32)ho)->a').replace('o->c','((Out*)(u32)ho)->c')
          J.append((x,(ht,bi,form,od,oh)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bdddbc',k,x,['-O2']); return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:8],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
open(S+'/bdd.cpp','w').write(J[R[0][2]][0])
