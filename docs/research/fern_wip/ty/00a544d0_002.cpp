// flags: -O2
#include "wkc2.h"
struct Ad_00a544d0 { u32 a, b; }; struct Tt_00a544d0; struct Sy_00a544d0 { u32 m_0; int m_4; int m_8; int y[14]; void* m_68; int m_72; void (*m_76)(void*, u16, u64); int x[5]; u32 m_100; u32 m_104; Ad_00a544d0 m_108; u32 m_116; Tt_00a544d0* m_120; };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" void fn_00a40130(const u8*, u8*);
extern "C" void fn_00a3cfac(void*, const u8*);
extern "C" { static int __attribute__((noinline)) stub_00a5265c(Tt_00a544d0*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a527d8(Sy_00a544d0*, u32, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }

extern "C" { static u32 __attribute__((noinline)) stub_00a53ea4(Sy_00a544d0*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" u32 fn_00a49664(int);
u32 f_00a544d0(Sy_00a544d0* s, int, const u8* p, int n) { if (!stub_00a5265c(s->m_120)) return 52013; u16 a; u8 b; fn_00a40130(p, &b); u32 v = fn_00a49664(b); fn_00a401d8(p + 1, &a); s->m_116 = a; fn_00a3cfac(&s->m_108, p + 3); if (n != 19) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } return stub_00a527d8(s, v, 0); }
