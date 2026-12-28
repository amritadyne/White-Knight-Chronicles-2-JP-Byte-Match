from hv1 import *; from cds import *
COM=H()+'''
struct Vz { V4 q; }; 
static inline void vz_(V4& d) { const V4 z = {0,0,0,0}; d = z; }
struct C4 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } void z() { const V4 z = {0,0,0,0}; q = z; } };
struct M3 { C4 a, b, c; void idn() { a.z(); b.z(); c.z(); a(0) = 1.0f; b(1) = 1.0f; c(2) = 1.0f; } };
struct T4 { M3 r; C4 t; void idn() { r.idn(); t.z(); } };
struct Cd : RO { u32 m_8; Cd() : m_8(0) {} virtual void c4(); };
'''
t=COM+'''
struct A0 { u16 ty; T4 a, b; A0() : ty(2) {} }; 
struct A1 { u16 ty; u8 en; float f4, f8; A1() : ty(9) {} };
struct A2 { u16 ty; u8 en; int i4, i8; A2() : ty(8) {} };
struct A3 { u16 ty; u8 en; A3() : ty(7) {} };
struct A4 { u16 ty; M3 a, b; A4() : ty(4) {} };
struct A5 { u16 ty; u8 en; A5() : ty(12) {} };
struct AT { A0 a0; A1 a1; A2 a2; A3 a3; A3 a3b; A4 a4; A5 a5; };
struct Dt : Cd { AT m_16 __attribute__((aligned(16))); Dt(); virtual void c5(); };
Dt::Dt() { m_16.a1.en = 0; m_16.a1.f4 = 0.01f; m_16.a1.f8 = 0.02f; m_16.a3.en = 1; m_16.a3b.en = 2; m_16.a2.en = 0; m_16.a2.i8 = 0; m_16.a2.i4 = 0; m_16.a4.a.idn(); m_16.a4.b.idn(); m_16.a0.a.idn(); m_16.a0.b.idn(); m_16.a5.en = 0; }
// as ._ZN2DtC1Ev 00e5c8e4
'''
if __name__=='__main__':
  go('00e5c8e4',t,w=180,m=50)
