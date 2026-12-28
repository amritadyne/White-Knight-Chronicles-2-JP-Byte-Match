import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
HK=['-O3','-fno-strict-aliasing','-fno-exceptions']
H='''#include <altivec.h>
typedef vector float V;
union Qr { V q; float f[4]; };
struct V4 { V q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; }
  inline void setZero() { q = (V){0.0f, 0.0f, 0.0f, 0.0f}; }
  inline void mul(float s) { Qr u; u.f[0] = s; q = vec_madd(q, vec_splat(u.q, 0), (V){0.0f, 0.0f, 0.0f, 0.0f}); }
  inline void addMul(float s, const V4& a) { Qr u; u.f[0] = s; q = vec_madd(a.q, vec_splat(u.q, 0), q); } };
struct M3 { V4 c0, c1, c2; V4& col(int i) { return (&c0)[i]; } const V4& col(int i) const { return (&c0)[i]; }
  float& operator()(int r, int c) { return col(c)(r); } const float& operator()(int r, int c) const { return col(c)(r); }
  void setZero() { @Z }
  void setIdentity() { @I } 
  void operator=(const M3& o) { @E } };
struct M6 { M3 m[2][2]; void inv(const M6& o); void setIdentity() { m[0][0].setIdentity(); m[0][1].setZero(); m[1][0].setZero(); m[1][1].setIdentity(); } };
void M6::inv(const M6& in) { M6 t; @C setIdentity();
  for (int c = 0; c < 2; c++) for (int i = 0; i < 3; i++) {
    float s = 1.0f / t.m[c][c](i, i); t.m[0][c].col(i).mul(s); t.m[1][c].col(i).mul(s); m[0][c].col(i).mul(s); m[1][c].col(i).mul(s);
    @L } }
'''
body='float f = -t.m[c][d](i, j); t.m[0][d].col(j).addMul(f, t.m[0][c].col(i)); t.m[1][d].col(j).addMul(f, t.m[1][c].col(i)); m[0][d].col(j).addMul(f, m[0][c].col(i)); m[1][d].col(j).addMul(f, m[1][c].col(i));'
Ls=['for (int d = 0; d < 2; d++) for (int j = 0; j < 3; j++) { if (d == c && j == i) continue; %s }'%body,
    'for (int d = 0; d < 2; d++) for (int j = 0; j < 3; j++) { if (d != c || j != i) { %s } }'%body,
    'for (int d = 0; d < 2; d++) for (int j = 0; j < 3; j++) { if (!(d == c && j == i)) { %s } }'%body,
    'for (int d = 0; d < 2; d++) { if (d == c) { for (int j = 0; j < 3; j++) if (j != i) { %s } } else for (int j = 0; j < 3; j++) { %s } }'%(body,body)]
Cs=['for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) t.m[a][b] = in.m[a][b];']
Es=['V a = o.c0.q, b = o.c1.q, c = o.c2.q; c0.q = a; c1.q = b; c2.q = c;','c0.q = o.c0.q; c1.q = o.c1.q; c2.q = o.c2.q;']
Zs=['col(0).setZero(); col(1).setZero(); col(2).setZero();','c0.setZero(); c1.setZero(); c2.setZero();']
Is=['setZero(); (*this)(0, 0) = 1.0f; (*this)(1, 1) = 1.0f; (*this)(2, 2) = 1.0f;','c0.setZero(); c1.setZero(); c2.setZero(); c0(0) = 1.0f; c1(1) = 1.0f; c2(2) = 1.0f;']
def mk(l,c,e,z,i): return H.replace('@Z',Zs[z]).replace('@I',Is[i]).replace('@E',Es[e]).replace('@C',Cs[c]).replace('@L',Ls[l])
J=[(mk(*q),str(q)) for q in itertools.product(range(4),range(1),range(2),range(2),range(2))]
if __name__=='__main__':
  r=run('010213c0','_ZN2M63invERKS_',J,HK); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:14]); open(S+'/w70.cpp','w').write(J[r[0][2]][0])
