import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
H='''#include <altivec.h>
typedef vector float V;
struct V4 { V q; inline void sub(const V4& a) { q = vec_sub(q, a.q); } inline void add(const V4& a) { q = vec_add(q, a.q); } };
struct M3 { V4 c0, c1, c2; V4& col(int i) { return (&c0)[i]; } const V4& col(int i) const { return (&c0)[i]; }
  inline void sub(const M3& o) { @B } };
struct M6 { M3 m[2][2]; void op(const M6& o); };
void M6::op(const M6& o) { @C }
'''
Bs=['c0.sub(o.c0); c1.sub(o.c1); c2.sub(o.c2);','V4* a = &c0; const V4* b = &o.c0; a[0].sub(b[0]); a[1].sub(b[1]); a[2].sub(b[2]);','for (int i = 0; i < 3; ++i) col(i).sub(o.col(i));','col(0).sub(o.col(0)); col(1).sub(o.col(1)); col(2).sub(o.col(2));']
Cs=['m[0][0].sub(o.m[0][0]); m[0][1].sub(o.m[0][1]); m[1][0].sub(o.m[1][0]); m[1][1].sub(o.m[1][1]);','for (int i = 0; i < 2; ++i) for (int j = 0; j < 2; ++j) m[i][j].sub(o.m[i][j]);']
J=[(H.replace('@B',x).replace('@C',y),(i,j)) for i,x in enumerate(Bs) for j,y in enumerate(Cs)]
if __name__=='__main__':
  r=run('01021a20','_ZN2M62opERKS_',J,['-O3','-fno-strict-aliasing','-fno-exceptions']); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r]); open(S+'/w64.cpp','w').write(J[r[0][2]][0])
