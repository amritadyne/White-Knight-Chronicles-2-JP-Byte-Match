from n80 import *
J=[]
P4=list(itertools.permutations(range(4)))
for o1 in P4:
  for o2 in P4:
    Vd='struct V { int x, y, z, w; void rst() { %s } void clr() { %s } ~V() { clr(); unsigned long long h = (u32)this; ((V*)(u32)h)->rst(); } };'%(st(o2),st(o1))
    x=W+Vd+'\nstruct Bs { virtual ~Bs() { fn_00085244(this); } static void operator delete(void* p) { fn_00085244(p); } };\nstruct Cl : Bs { u32 q[9]; V a, b, c, d, e, f; virtual ~Cl(); };\nCl::~Cl() { }\n'
    J.append((x,(o1,o2,'-fno-exceptions')))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:8],sep='\n')
open(S+'/bea.cpp','w').write(J[R[0][2]][0])
