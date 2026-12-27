#include "wkc2.h"
struct En_00ab8508 { u64 m_0; u64 y; u64 m_16; s64 m_24; u32 m_32a : 1; u32 m_32b : 1; u32 m_32 : 30; u32 m_36; u64 m_40, m_48; };
struct Fc_00ab8508 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void b0(); virtual void b1(); virtual void b2(); virtual void aa(int, const char*); char z[148]; char m_152[68]; u32 m_220; int m_224; En_00ab8508* m_228; }; extern "C" { void fn_00adeb80(void*); void fn_00adead4(void*); }
extern "C" { static int __attribute__((noinline)) stub_00ab7110(Fc_00ab8508*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00ab8508(Fc_00ab8508* p, s64 n) { if ((s64)p->m_224 * p->m_220 <= n) { p->a7(); return; } fn_00adeb80(p->m_152); s64 t = 0; for (int i = 0; n > t && i < p->m_224; i++) { int k = stub_00ab7110(p, 0); En_00ab8508* e = &p->m_228[k]; if (e->m_0 - 2 <= 1) break; t += e->m_32; p->aa(k, "cache-flushprt"); } fn_00adead4(p->m_152); }
// as ._Z10f_00ab8508P11Fc_00ab8508x 00ab8508
