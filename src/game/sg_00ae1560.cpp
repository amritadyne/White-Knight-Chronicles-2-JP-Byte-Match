#include "wkc2.h"
struct Mc_00ae1560 { int s[4]; u32 m_16, m_20; char m_24[80]; u8 m_104; };
extern "C" { static void __attribute__((noinline)) stub_00ae0980(Mc_00ae1560*, const char*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" void* fn_00bc8580(void*, const void*, u32);
void f_00ae1560(Mc_00ae1560* p, const char* s, u32 n) { if (p->m_104) return; u32 i; u32 k = (p->m_16 >> 3) & 63; if ((p->m_16 += n << 3) < (n << 3)) p->m_20++; p->m_20 += n >> 29; u32 q = 64 - k; if (n >= q) { fn_00bc8580(p->m_24 + k, s, q); stub_00ae0980(p, p->m_24); for (i = q; i + 63 < n; i += 64) stub_00ae0980(p, &s[i]); k = 0; } else i = 0; fn_00bc8580(p->m_24 + k, &s[i], n - i); }
// as ._Z10f_00ae1560P11Mc_00ae1560PKcj 00ae1560
