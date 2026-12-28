// flags: -O2
#include "wkc2.h"
struct Rd { char* m_0; u32 m_4; };
static int __attribute__((noinline)) stub_00a4045c(const void*, u16*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(Rd* r, u32 o) { unsigned long long h__ = (u32)r; if (!r || !r->m_0 || !r->m_4 || r->m_4 <= o) return -1; u16 b; if (stub_00a4045c((r->m_0 + o), &b)) return -1; int n; switch (b >> 12) { case 0: case 1: n = 1; break; case 4: case 5: n = 2; break; case 8: case 9: n = 4; break; case 12: case 13: n = 8; break; case 2: case 3: case 6: case 7: case 10: case 11: case 14: case 15: if (stub_00a4045c((((Rd*)(u32)h__)->m_0 + 2), &b)) return -1; n = b; break; default: return -1; } if (o + 2 + n > r->m_4) return -1; return n; }
// as ._Z1fP2Rdj 00a76bd8
