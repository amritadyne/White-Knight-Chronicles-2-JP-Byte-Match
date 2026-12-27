#include "wkc2.h"
struct Rq { s8 a, b, c, d; int y; s64 v[4]; }; typedef void (*Cb)(u32, int, s64); struct Sl { u32 m_0; int m_4, m_8; int y; Rq m_16; Cb m_56; int w; };
struct Qu; struct En { int z; Qu* m_4; char x[64]; }; struct Gg { int z; En* m_4; }; extern "C" { extern Gg g_0153d1c0_; s64 fn_00aabf70(int, int, Rq*); Sl* fn_00aaec08(Qu*, int); void fn_00aaee4c(Qu*); }
static int __attribute__((noinline)) stub_00aabf2c(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(u32 k, int a, int b, int c, int d, Rq* p, Cb cb) { p->a = a; p->b = b; p->c = c; p->d = d; if (stub_00aabf2c(a)) { s64 r = fn_00aabf70(a, d, p); if (cb) cb(k, d, r); } else { En* e = &g_0153d1c0_.m_4[b]; Sl* s = fn_00aaec08(e->m_4, c); s->m_0 = k; s->m_4 = a; s->m_8 = d; s->m_16 = *p; s->m_56 = cb; fn_00aaee4c(e->m_4); } }
// as ._Z1fjiiiiP2RqPFvjixE 00ab0d38
