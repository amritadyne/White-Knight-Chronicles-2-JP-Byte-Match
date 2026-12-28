#include <altivec.h>
typedef vector float V;
union Qr_01021ed8 { V q; float f[4]; };
struct V4_01021ed8 { V q; V4_01021ed8() {} V4_01021ed8(const V4_01021ed8& o) : q(o.q) {} void operator=(const V4_01021ed8& o) { q = o.q; } float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; }
  inline void setZero() { q = (V){0.0f, 0.0f, 0.0f, 0.0f}; }
  inline void mul(float s) { Qr_01021ed8 u; u.f[0] = s; q = vec_madd(q, vec_splat(u.q, 0), (V){0.0f, 0.0f, 0.0f, 0.0f}); }
  inline void addMul(float s, const V4_01021ed8& a) { Qr_01021ed8 u; u.f[0] = s; q = vec_madd(a.q, vec_splat(u.q, 0), q); } };
struct M3_01021ed8 { V4_01021ed8 c0, c1, c2; V4_01021ed8& col(int i) { return (&c0)[i]; } const V4_01021ed8& col(int i) const { return (&c0)[i]; }
  float& operator()(int r, int c) { return col(c)(r); } const float& operator()(int r, int c) const { return col(c)(r); }
  void setZero() { col(0).setZero(); col(1).setZero(); col(2).setZero(); }
  void setIdentity() { setZero(); (*this)(0, 0) = 1.0f; (*this)(1, 1) = 1.0f; (*this)(2, 2) = 1.0f; } 
};
struct M6_01021ed8 { M3_01021ed8 m[2][2]; M3_01021ed8& e(int r, int c) { return m[r][c]; } const M3_01021ed8& e(int r, int c) const { return m[r][c]; } void inv(const M6_01021ed8& o); void setIdentity() { m[0][0].setIdentity(); m[0][1].setZero(); m[1][0].setZero(); m[1][1].setIdentity(); } };
void M6_01021ed8::inv(const M6_01021ed8& in) { M6_01021ed8 t(in); setIdentity();
  for (int c = 0; c < 2; c++) for (int i = 0; i < 3; i++) {
    { float s = 1.0f / t.m[c][c](i, i); t.m[0][c].col(i).mul(s); t.m[1][c].col(i).mul(s); m[0][c].col(i).mul(s); m[1][c].col(i).mul(s); }
    for (int d = 0; d < 2; d++) for (int j = 0; j < 3; j++) { if (d != c || j != i) { float f = -t.m[c][d](i, j); t.m[0][d].col(j).addMul(f, t.m[0][c].col(i)); t.m[1][d].col(j).addMul(f, t.m[1][c].col(i)); m[0][d].col(j).addMul(f, m[0][c].col(i)); m[1][d].col(j).addMul(f, m[1][c].col(i)); } } } }
// as ._ZN11M6_01021ed83invERKS_ 01021ed8
