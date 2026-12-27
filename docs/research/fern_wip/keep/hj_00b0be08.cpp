#include "wkc2.h"
extern "C" { u32 fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); void fn_00bc8580(void*, const void*, u32); }
struct Ar { u16* p; u32 n; void c() { if (p) fn_00b2e380(p, n * 2); p = 0; n = 0; } void a(u32 m) { if (m) { p = (u16*)fn_00b2e4dc(m * 2, 16); n = m; } } void rs(u32 m) { if (m == n) return; c(); a(m); } void set(const void* s, int m) { rs(m); fn_00bc8580(p, s, m * 2); } };
struct Tt { char z[16]; int m_16; int m_20; int m_24; Ar m_28; };
void f(Tt* p, int a, const void* s, int n, s64 k) { if (k != 1) return; p->m_16 = a; p->m_24 = n; p->m_20 = k; p->m_28.set(s, n); }
// as ._Z1fP2TtiPKvix 00b0be08
