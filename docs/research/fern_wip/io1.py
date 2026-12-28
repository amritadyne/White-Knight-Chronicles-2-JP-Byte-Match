from hv1 import *; from cds import *; import itertools
t=H()+'''
#include <ppu_intrinsics.h>
struct Sh : RO { u32 m_8; int m_c; Sh(int t) : m_8(0), m_c(t) {} virtual ~Sh() {} };
struct Hf : Sh { int m_10, m_14; float m_18; hkBool m_1c, m_1d; hkV m_20, m_30, m_40, m_50; 
  Hf() : Sh(13), m_1d(true) {} virtual ~Hf() {}
  virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual float ha(int x, int z) const; virtual hkBool fl() const; };
static inline float mx2(float a, float b) { return __fsels(a - b, a, b); } static inline float mn2(float a, float b) { return __fsels(a - b, b, a); }
struct Cf : Hf { Ar<u16> m_60; hkBool m_6c; float m_70, m_74; Cf(const Hf* o); virtual ~Cf() {} virtual float ha(int, int) const; virtual hkBool fl() const; u16 cp(float h) const { return (u16)(int)((h - m_70) / m_74); } };
Cf::Cf(const Hf* o) { m_10 = o->m_10; m_14 = o->m_14; m_6c = o->fl(); m_20 = o->m_20; m_30 = o->m_30; m_40 = o->m_40; m_50 = o->m_50; m_18 = o->m_18;
  m_60.ss(m_10 * m_14); float lo = 3.4e38f, hi = -3.4e38f;
  for (int z = 0; z < m_14; z++) for (int x = 0; x < m_10; x++) { const float h = o->ha(x, z); hi = mx2(h, hi); lo = mn2(h, lo); }
  m_70 = lo; m_74 = (hi - lo) / 65535.0f;
  for (int z = 0; z < m_14; z++) for (int x = 0; x < m_10; x++) m_60[z * m_10 + x] = cp(o->ha(x, z)); }
// as ._ZN2CfC1EPK2Hf 00de0408
'''
if __name__=='__main__': go('00de0408',t,w=190,m=60)
