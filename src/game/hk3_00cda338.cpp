#include "wkc2.h"
struct Em {}; struct Pm { void* d; int n; int h; Pm() __asm__("fn_00cb8350"); ~Pm() __asm__("fn_00cb8e40"); };
struct RV { virtual ~RV() {} u16 m_4, m_6; RV() : m_6(1) {} }; struct Dv : RV { Pm m_8; int m_20; Dv(); virtual ~Dv(); virtual void z(); };
Dv::Dv() { m_20 = 0; }
// as ._ZN2DvC2Ev 00cda338
// as ._ZN2DvC1Ev 00cda5ac
