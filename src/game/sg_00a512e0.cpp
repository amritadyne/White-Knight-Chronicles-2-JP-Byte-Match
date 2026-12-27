#include "wkc2.h"
struct Kk_00a512e0 { int z; int m_4; char y[4]; int m_12; }; struct Ob_00a512e0 { char z[4]; int m_4; int y; Kk_00a512e0* m_12; }; struct Sy_00a512e0 { int m_0; int* m_4; int m_8, m_12; char z[84]; int m_100; int m_104; char m_108[12]; void* m_120; int m_124; Ob_00a512e0* m_128; };
extern "C" void fn_00a3cfac(void*, const u8*);
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" { static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a40114(u8*, u8);
extern "C" void fn_00a401b4(u8*, u16);
extern "C" { static u32 __attribute__((noinline)) stub_00a4ef04(void*, int, u16, void*, int, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a512e0(Sy_00a512e0* s, int, const u8* p, u32 n) { u16 b, a, c; u32 l; if (s->m_8 != 6 || s->m_12 != 1 || n <= 1) return 52000; fn_00a401d8(p, &a); if (a != s->m_100) return 52000; if (n <= 3) return 52000; fn_00a402dc(p + 2, &l); if (s->m_104 != (int)l) return 52000; if (n <= 7) return 52000; fn_00a401d8(p + 6, &b); if (n <= 23) return 52000; fn_00a3cfac(s->m_108, p + 8); if (n <= 25) return 52000; fn_00a401d8(p + 24, &c); *s->m_4 = c; u32 r = stub_00a4ef04(s->m_120, 23, 0xffff, 0, 0, 192); if (r) return r; s->m_8 = 7; return r; }
// as ._Z10f_00a512e0P11Sy_00a512e0iPKhj 00a512e0
