#include "wkc2.h"
struct Kk { int z; int m_4; char y[4]; int m_12; }; struct Ob { char z[4]; int m_4; int y; Kk* m_12; }; struct Sy { int m_0; int* m_4; int m_8, m_12; char z[84]; int m_100; int m_104; char m_108[12]; void* m_120; int m_124; Ob* m_128; };
extern "C" void fn_00a3cfac(void*, const u8*);
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a40114(u8*, u8);
extern "C" void fn_00a401b4(u8*, u16);
static u32 __attribute__((noinline)) stub_00a4fc08(Sy*, Ob*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Sy* s, int, const u8* p, u32 n) { int q = s->m_12; if (q != 1) return 52000; Ob* o = s->m_128; if (!o) return 3; if (n <= 15) return 52000; fn_00a3cfac(&o->m_12->m_4, p); if (n <= 17) return 52000; u16 k; fn_00a401d8(p + 16, &k); o->m_12->m_12 = k; if (!k) return 52000; o->m_4 = q; u32 r = stub_00a4fc08(s, o); if (r) return r; s->m_8 = 6; return r; }
// as ._Z1fP2SyiPKhj 00a511c0
