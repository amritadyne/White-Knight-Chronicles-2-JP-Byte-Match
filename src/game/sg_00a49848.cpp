#include "wkc2.h"
struct Ad_00a49848 { u32 a, b, c; }; struct Cn_00a49848 { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad_00a49848*, int); int z5[5]; void* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(void*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" { static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a40114(u8*, u8);
extern "C" void fn_00a401b4(u8*, u16);
u32 f_00a49848(Cn_00a49848* c, int t, const u8* p, u32 n) { u16 x; u32 k; u32 h; const u8* q; if ((t == 2 || t == 3 || t == 4 || t == 53 || t == 50 || t == 51 || t == 52 || t == 54) && t != 10) { if (n <= 1) return 52000; fn_00a401d8(p, &x); k = x; h = 2; q = p + 2; } else if (t == 10) { k = 0xffff; h = 0; q = p; } else return 2; if (c->m_80) { u32 id = c->m_0; c->m_80(c->m_68, k, q, n - h); if (!stub_00a49414(id)) return 52003; } return 0; }
// as ._Z10f_00a49848P11Cn_00a49848iPKhj 00a49848
