#include "wkc2.h"
struct Nd_00a65ee8 { u16 m_0; int m_4; void* m_8; int m_12; void* m_16; void* m_20; }; struct Rs_00a65ee8 { void* m_0; u16 m_4; Nd_00a65ee8** m_8; u32 m_12; };
extern "C" void*  fn_00a3fdbc(void**, u32);
Rs_00a65ee8* f_00a65ee8(void* a, Nd_00a65ee8** v, u32 sz) { if (!v) return 0; u16 n = sz / 4; if (!n) return 0; u16 i = 0; u32 m = 0; for (; i < n; i++) { Nd_00a65ee8* e = v[i]; if (!e || e->m_0 != i || !e->m_20 || !e->m_16 || !e->m_8) return 0; m |= 1 << i; } void* p; fn_00a3fdbc((void**)((u32)&p & ~15), 16); Rs_00a65ee8* r = (Rs_00a65ee8*)p; r->m_0 = a; r->m_8 = v; r->m_4 = n; r->m_12 = m; return r; }
// as ._Z10f_00a65ee8PvPP11Nd_00a65ee8j 00a65ee8
