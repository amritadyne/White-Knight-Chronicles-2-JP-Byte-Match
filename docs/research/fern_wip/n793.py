import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n790 import *
o=OO+'#define XS_DTJ\n#define XS_TDW 3\n#define XS_TIDY_CALL\n'
def H2(*p):
  def f(t):
    for a,b in p: assert a in t,a; t=t.replace(a,b)
    return t
  return f
N='  bool nz = false;\n'; G='  u32 gi = 0;\n'; SD='  bool sd = false;\n'
V={'0':lambda t:t,'a':H2((N,''),(G,N+G)),'b':H2((N,''),(G,G+N)),'c':H2((SD+N,N+SD)),'d':H2((N,'  int nz = 0;\n'),('nz = true','nz = 1')),'e':H2((G,''),(N,N+G)),'f':H2((G,''),(SD,SD+G)),'g':H2((G,''),(SD,G+SD)),
'h':H2(('++p, nz = true;','nz = true, ++p;')),'i':H2(('else { gs.appendi((u32)1, \'\\0\'); ++gi; }','else { ++gi; gs.appendi((u32)1, \'\\0\'); }')),
'j':H2((G,'  u32 gi;\n  gi = 0;\n')),'k':H2((N,'  bool nz;\n'),(G,G+'  nz = false;\n')),'l':H2((G,'  size_t gi = 0;\n'.replace('size_t','u32')+'  { int k_ = dl + 1; k_++; }\n')),'m':H2((G,'  { int k_ = dl + 1; k_++; }\n'+G))}
J=[(nar(o,n,uf=UFS['c'],f=V[k]),k+str(n)) for k in V for n in (240,)]
r=run(AN,SN,J,['-O2']); print([x[:2] for x in r][:20])
open(S+'/t7.cpp','w').write(J[r[0][2]][0])
