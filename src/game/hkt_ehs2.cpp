#include "wkc2.h"
struct Cnt { int m_0; int m_4; };
struct O { virtual void f(); virtual void g(); Cnt* m_4; void rel() { if (--m_4->m_4 != 0) return; g(); } int rel2() { int k = --m_4->m_4; if (k == 0) g(); return k; } };
struct Al { ~Al() {} };
struct Hd : Al { u32* m_p; u32 m_off; ~Hd() { if (m_p) { O* o = (O*)(*m_p + m_off); if (--o->m_4->m_4 == 0) o->g(); m_p = 0; m_off = 0; } } };
struct stub_R { virtual void k(); virtual ~stub_R(); char pad[20]; };
__attribute__((noinline)) stub_R::~stub_R() { asm volatile(""); }
struct C_00c464ec : stub_R { Hd m_24; virtual void k(); virtual ~C_00c464ec(); };
C_00c464ec::~C_00c464ec() {}
struct C_00c465ac : stub_R { Hd m_24; virtual void k(); virtual ~C_00c465ac(); };
C_00c465ac::~C_00c465ac() {}
