from lv11 import *
T={}; I='#include "wkc2.h"\n#include <altivec.h>\ntypedef __vector float V4;\n'
g='extern const float g_14328c0[4];\nextern const float g_14328d0[12];'
for i,cc in enumerate(('hkV() {} hkV(const hkV& o) { q = vec_ld(0, (const V4*)&o); }','hkV() {} hkV(const hkV& o) { vec_st(vec_ld(0, (const float*)&o), 0, (float*)this); }','hkV() {} hkV(const hkV& o) { q = o.q; }','hkV() {} hkV(const hkV& o) { q = o.q; } void operator=(const hkV& o) { q = o.q; }','hkV() {} hkV(const V4& o) : q(o) {}')):
  for j,m in enumerate(('struct M3 { hkV a, b, c; M3() {} };','struct M3 { hkV c[3]; hkV& col(int i) { return c[i]; } const hkV& col(int i) const { return c[i]; } M3(const M3& o) { col(0) = o.col(0); col(1) = o.col(1); col(2) = o.col(2); } };','struct M3 { hkV a, b, c; M3(const M3& o) { a = o.a; b = o.b; c = o.c; } };','struct M3 { hkV a, b, c; M3(const M3& o) : a(o.a), b(o.b), c(o.c) {} };','struct M3 { hkV c[3]; hkV& col(int i) { return c[i]; } const hkV& col(int i) const { return c[i]; } M3(const M3& o) { int i = 2; do { col(i) = o.col(i); } while (--i >= 0); } };','struct M3 { hkV c[3]; hkV& col(int i) { return c[i]; } const hkV& col(int i) const { return c[i]; } M3(const M3& o) { for (int i = 0; i < 3; i++) col(i) = o.col(i); } };','struct M3 { hkV a, b, c; M3(const M3& o) { hkV x = o.a, y = o.b, z = o.c; a = x; b = y; c = z; } };','struct M3 { hkV a, b, c; M3(const M3& o) { const hkV& x = o.a; const hkV& y = o.b; const hkV& z = o.c; a = x; b = y; c = z; } };')):
      for u in (0,1):
       for r in ('(const hkV&)g_14328c0',):
        T['00c897d8',i,j,u]=I+'struct hkV { V4 q; %s };\n%s\n%s\nextern const hkV hkI; extern const M3 hkJ;\nconst hkV hkI = %s;\nconst M3 hkJ = %s;\n'%(cc,m,g,r,r.replace('hkV','M3').replace('8c0','8d0') if not u else '*(const M3*)(u32)g_14328d0')
for fl in (H.FLAGS,'-O3 -fno-strict-aliasing -fno-exceptions -fno-section-anchors'):
    r=score(T,fl); print([(x[0],)+x[1][1:] for x in r[:5]],r[-1] if r[-1][0]<0 else ''); keep(T,r,fl)
