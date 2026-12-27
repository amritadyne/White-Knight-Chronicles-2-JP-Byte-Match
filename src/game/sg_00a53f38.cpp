#include "wkc2.h"
struct Ad_00a53f38 { u32 a, b; }; struct Tt_00a53f38; struct Sy_00a53f38 { u32 m_0; int m_4; int m_8; int y[14]; void* m_68; int m_72; void (*m_76)(void*, u16, u64); int x[5]; u32 m_100; u32 m_104; Ad_00a53f38 m_108; u32 m_116; Tt_00a53f38* m_120; };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" void fn_00a40130(const u8*, u8*);
extern "C" void fn_00a3cfac(void*, const u8*);
extern "C" { static int __attribute__((noinline)) stub_00a5265c(Tt_00a53f38*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a527d8(Sy_00a53f38*, int, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }

extern "C" { static u32 __attribute__((noinline)) stub_00a53ea4(Sy_00a53f38*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a53f38(Sy_00a53f38* s, int, const u8* p, int n) { if (!stub_00a5265c(s->m_120)) return 52013; u16 c; u16 a; u32 l; fn_00a401d8(p, &a); s->m_100 = a; fn_00a402dc(p + 2, &l); s->m_104 = l; fn_00a401d8(p + 6, &c); s->m_116 = c; fn_00a3cfac(&s->m_108, p + 8); if (n != 24) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } u32 e = stub_00a53ea4(s); if (e) return e; s->m_8 = 7; return 0; }
// as ._Z10f_00a53f38P11Sy_00a53f38iPKhi 00a53f38
