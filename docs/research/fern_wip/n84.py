from n80 import *
J=[]
TY=['int','float','short*','struct Q1*']
def parts():
    out=set()
    for t in itertools.product(range(4),repeat=4):
        m={};c=[]
        for v in t: c.append(m.setdefault(v,len(m)))
        out.add(tuple(c))
    return sorted(out)
O=[(1,2,3,0),(0,1,2,3),(1,0,2,3),(3,2,1,0),(1,2,0,3)]
for p in parts():
  for tv in (0,1):
    ty=TY if not tv else ['short*','int','struct Q1*','char*']
    f=' '.join('%s %s;'%(ty[p[i]],'xyzw'[i]) for i in range(4))
    for o1 in O:
      for o2 in O:
        x=W+'struct Q1; struct V { %s ~V() { %s unsigned long long h = (u32)this; V* v = (V*)(u32)h; %s } };'%(f,st(o1),st(o2,'v->'))+'\nstruct Bs { virtual ~Bs() { fn_00085244(this); } static void operator delete(void* p) { fn_00085244(p); } };\nstruct Cl : Bs { u32 q[9]; V a, b, c, d, e, f; virtual ~Cl(); };\nCl::~Cl() { }\n'
        J.append((x,(p,tv,o1,o2,'-fno-exceptions')))
R=sorted(ThreadPool(3).map(g,[(k+20000,j) for k,j in enumerate(J)])); print(len(J),*R[:8],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
open(S+'/bea.cpp','w').write(J[R[0][2]-20000][0])
