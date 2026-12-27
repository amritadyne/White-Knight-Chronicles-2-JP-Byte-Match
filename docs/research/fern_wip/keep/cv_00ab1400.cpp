#include "wkc2.h"
struct Rq { s8 a, b, c, d; int y; s64 v[4]; }; typedef void (*Cb)(u32, int, int); struct Sl { u32 m_0; int m_4, m_8; int y; Rq m_16; Cb m_56; int w; };
struct Qu; struct Th { int z; Qu* m_4; Sl m_8; }; extern "C" { int fn_00aabf70(int, int, Rq*); Sl* fn_00aaecdc(Qu*); void fn_00aac14c(int); void fn_00aaf2f4(Qu*); void fn_00aae83c(Qu*); void fn_00aae880(Qu*); }
int f(const Th* t_c) { Th* t = (Th*)t_c; while (Sl* p = fn_00aaecdc(t->m_4)) { t->m_8 = *p; fn_00aaf2f4(t->m_4); fn_00aac14c(t->m_8.m_4); int r = -1; if (t->m_8.m_0) r = fn_00aabf70(t->m_8.m_4, t->m_8.m_8, &t->m_8.m_16); if (t->m_8.m_56) t->m_8.m_56(t->m_8.m_0, t->m_8.m_8, r); fn_00aae83c(t->m_4); __builtin_memset(&t->m_8, 0, 64); fn_00aae880(t->m_4); } return 1; }
// as ._Z1fP2Th 00ab1400
