#include "wkc2.h"
struct Rq_00ab0d38 { s8 a, b, c, d; int y; s64 v[4]; }; typedef void (*Cb)(u32, int, s64); struct Sl_00ab0d38 { u32 m_0; int m_4, m_8; int y; Rq_00ab0d38 m_16; Cb m_56; int w; };
struct Qu_00ab0d38; struct En_00ab0d38 { int z; Qu_00ab0d38* m_4; char x[64]; }; struct Gg_00ab0d38 { int z; En_00ab0d38* m_4; }; extern "C" { extern Gg_00ab0d38 g_0153d1c0_; s64 fn_00aabf70(int, int, Rq_00ab0d38*); Sl_00ab0d38* fn_00aaec08(Qu_00ab0d38*, int); void fn_00aaee4c(Qu_00ab0d38*); }
extern "C" int  fn_00aabf2c(int);
void f_00ab0d38(u32 k, int a, int b, int c, int d, Rq_00ab0d38* p, Cb cb) { p->a = a; p->b = b; p->c = c; p->d = d; if (fn_00aabf2c(a)) { s64 r = fn_00aabf70(a, d, p); if (cb) cb(k, d, r); } else { En_00ab0d38* e = &g_0153d1c0_.m_4[b]; Sl_00ab0d38* s = fn_00aaec08(e->m_4, c); s->m_0 = k; s->m_4 = a; s->m_8 = d; s->m_16 = *p; s->m_56 = cb; fn_00aaee4c(e->m_4); } }
// as ._Z10f_00ab0d38jiiiiP11Rq_00ab0d38PFvjixE 00ab0d38
