#include "wkc2.h"
struct Ad { u32 a, b; }; struct Tt; struct Sy { u32 m_0; int m_4; int m_8; int y[14]; void* m_68; int m_72; void (*m_76)(void*, u16, u64); int x[5]; u32 m_100; u32 m_104; Ad m_108; u32 m_116; Tt* m_120; };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" void fn_00a40130(const u8*, u8*);
extern "C" void fn_00a3cfac(void*, const u8*);
static int __attribute__((noinline)) stub_00a5265c(Tt*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a527d8(Sy*, u32, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a49664(u8) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Sy* s, int, const u8* p, int n) { if (!stub_00a5265c(s->m_120)) return 52013; u8 t; u16 x; fn_00a40130(p, &t); u32 m = stub_00a49664(t); fn_00a401d8(p + 1, &x); s->m_116 = x; fn_00a3cfac(&s->m_108, p + 3); if (n != 19) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } return stub_00a527d8(s, m, 0); }
// as ._Z1fP2SyiPKhi 00a544d0
