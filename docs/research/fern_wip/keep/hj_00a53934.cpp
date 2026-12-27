#include "wkc2.h"
struct Tt; struct Sy { int z[2]; int m_8; int y[14]; void* m_68; void (*m_72)(void*, int, void*, u16); int x[6]; void* m_100; int w[3]; u32 m_116; Tt* m_120; };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" int fn_00a5265c(Tt*);
static u32 __attribute__((noinline)) stub_00a527d8(Sy*, int, int, u16, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a5265c(Tt*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Sy* s, int, const u8* p, int n) { if (!stub_00a5265c(s->m_120)) return 52013; u16 k; fn_00a401d8(p, &k); s->m_116 = k; if (n == 2) { s->m_72(s->m_68, 1, s->m_100, k); s->m_8 = 8; return 0; } u32 r = stub_00a527d8(s, 1, 0, k, 0); if (r) return r; return 52018; }
// as ._Z1fP2SyiPKhi 00a53934
