#include "wkc2.h"
struct Cnt_00c467c4 { int m_0; int m_4; };
struct O_00c467c4 { virtual void f(); virtual void g(); Cnt_00c467c4* m_4; void rel() { if (--m_4->m_4 != 0) return; g(); } int rel2() { int k = --m_4->m_4; if (k == 0) g(); return k; } };
struct Al_00c467c4 { ~Al_00c467c4() {} };
struct Hd_00c467c4 : Al_00c467c4 { u32* m_p; u32 m_off; ~Hd_00c467c4() { if (m_p) { O_00c467c4* o = (O_00c467c4*)(*m_p + m_off); if (--o->m_4->m_4 == 0) o->g(); m_p = 0; m_off = 0; } } };
struct R_00c467c4_00c467c4 { virtual void k(); virtual ~R_00c467c4_00c467c4() {} };
struct C_00c467c4_00c467c4 : R_00c467c4_00c467c4 { Hd_00c467c4 m; virtual void k(); virtual ~C_00c467c4_00c467c4(); };
C_00c467c4_00c467c4::~C_00c467c4_00c467c4() {}
// as ._ZN19C_00c467c4_00c467c4D0Ev 00c467c4
// as ._ZN19C_00c467c4_00c467c4D1Ev 00c46898
