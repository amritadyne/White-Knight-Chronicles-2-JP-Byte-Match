#include "wkc2.h"
struct Cn { u32 m_0; int z; int m_8; int z1[13]; u8 m_64; void* m_68; void (*m_72)(void*, int, void*, u32, int); int y1[6]; void* m_100; int y2[3]; u32 m_116; void* m_120; int y3[4]; u32 (*m_140)(u32, void*); u32 (*m_144)(void*, int, u16, u8*, int, int); };
extern "C" void fn_00a401d8(const u8*, u16*);
static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Cn* c, int, const u8* p, u32 n) { u32 r = 52000; if (n > 1) { u16 k; fn_00a401d8(p, &k); c->m_116 = k; if (!c->m_64) c->m_116 = 1; c->m_8 = 8; r = 0; if (c->m_72) { u32 id = c->m_0; c->m_72(c->m_68, 1, c->m_100, c->m_116, 0); if (stub_00a49414(id) == 0) r = 52003; } } return r; }
// as ._Z1fP2CniPKhj 00a4f138
