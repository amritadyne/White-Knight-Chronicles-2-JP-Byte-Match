#include "wkc2.h"
struct Ad_00a4944c { u32 a, b, c; }; struct Cn_00a4944c { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, u32); int z4[2]; void (*m_96)(void*, u16, Ad_00a4944c*, int); int z5[5]; void* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(void*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" { static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a40114(u8*, u8);
extern "C" void fn_00a401b4(u8*, u16);
u32 f_00a4944c(Cn_00a4944c* c, int, const u8* p, u32 n) { if (!n) return 52000; u32 k; switch (*p) { case 0: k = 0; break; case 1: k = 1; break; case 2: k = 2; break; case 3: k = 3; break; case 5: k = 5; break; case 6: k = 6; break; case 7: k = 7; break;  default: return 52000; } if (c->m_84) { u32 id = c->m_0; c->m_84(c->m_68, k); if (!stub_00a49414(id)) return 52003; } return 0; }
// as ._Z10f_00a4944cP11Cn_00a4944ciPKhj 00a4944c
