#include "wkc2.h"
struct Ad { u32 a, b; }; struct Tt; struct Sy { u32 m_0; int m_4; int m_8; int y[14]; void* m_68; int m_72; void (*m_76)(void*, u16, u64, bool); int x[5]; u32 m_100; u32 m_104; Ad m_108; u32 m_116; Tt* m_120; };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" void fn_00a40130(const u8*, u8*);
extern "C" void fn_00a3cfac(void*, const u8*);
static int __attribute__((noinline)) stub_00a5265c(Tt*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a527d8(Sy*, int, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Sy* s, int t, const u8* p, int n) { if (!stub_00a5265c(s->m_120)) return 52013; u16 k; u32 l; fn_00a401d8(p, &k); fn_00a402dc(p + 2, &l); fn_00a3cfac(&s->m_108, p + 6); int need = 22; int o = 0; if (t == 8) { need = 86; o = 1; } if (need != n) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } if (s->m_76) s->m_76(s->m_68, k, s->m_108.b | ((u64)s->m_108.a << 32), o); return 0; }
// as ._Z1fP2SyiPKhi 00a53d40
