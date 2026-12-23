extern "C" void stub_any();
#include "wkc2.h"
extern "C" { u32 fn_01059248(u32, u16*, u32); void fn_00b2a538(void*); void fn_00bc8190(void*); }
#define TR __asm__ volatile ("tw 31,1,1")
struct E8 { u8 u; u32 g; };
struct Pm { int a, b; u32 q; int c[3]; u32 n; char x[580]; E8 e[4]; E8& at(u32 i) { if (i >= n) TR; return e[i]; } };
void f(Pm* t, u32 k) { if (k == 0xffffffff) return; if (t->at(k >> 16).g != (k & 0xffff)) return; E8& o = t->at(k >> 16); if (!o.u) return; u16 m = 1 << (k >> 16); if (fn_01059248(t->q, &m, 1)) TR; o.u = 0; }
// as ._Z1fP2Pmj 00b2ac1c
