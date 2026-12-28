import bat,os,itertools,re
from swd import *
from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00c38a88'); s=open(S+'/vq_g18.cpp').read()
r=compf('8insert_nE',1,s,['-O2']); print([(i,x,y) for i,(x,y) in enumerate(zip(T,r[1])) if x!=y][:14],len(r[1]))
b=s[s.index('::insert_n('):]; print(b)
print(re.findall(r'.*GV_AI static void destroy.*|.*destroy1\(.*\{ .*T::tidy.*|.*void ufilln.*',s))
NV=re.search(r'destroy\w*\(nv, p\);',b)[0]; NM=re.search(r'destroy\w*\((f|q), l\);',b)[0]; print(NV,NM)
F=['destroy(%s, %s);','destroyx(%s, %s);','for (T* q = %s; q != %s; ++q) destroy1(q);','for (T* q = %s; q != %s; ++q) q->~T();','{ T* const q0 = %s; destroy(q0, %s); }','destroyy(%s, %s);','destroyz(%s, %s);','destroyw(%s, %s);']
X='  GV_AI static void destroyy(T* a, T* b) { while (a != b) destroy1(a++); }\n  GV_AI static void destroyz(T* a, T* b) { while (a != b) { a->~T(); a++; } }\n  GV_AI static void destroyw(T* const a0, T* b) { T* a = a0; for (; a != b; ++a) destroy1(a); }\n  GV_AI static void fill('
OV=re.search(r'    T\* const nv = .*',s)[0]
OVV=[OV,'    T* nv = allocate(cap); T* p = nv;','    T* nv = allocate(cap); T* const n0 = nv; T* p = n0;','    T* p = allocate(cap); T* const nv = p;','    T* nv = allocate(cap); T* p; p = nv;']
J=[]
for i,a in enumerate(F):
  for j,c in enumerate(F):
    for k,o in enumerate(OVV):
      z=s.replace('  GV_AI static void fill(',X,1).replace(NV,a%('nv','p')).replace(NM,c%('f','l')).replace(OV,o); J.append((i,j,k,z))
def f(t):
    n,(i,j,k,z)=t; r=compf('8insert_nE',n,z,['-O2']); return (bat.sc(T,r[1]) if r!='x' else 9999,i,j,k,z)
R=sorted(ThreadPool(4).map(f,list(enumerate(J)))); print(len(R),[x[:4] for x in R[:12]]); open(S+'/vp6.cpp','w').write(R[0][4]); print(ERR[:1])
