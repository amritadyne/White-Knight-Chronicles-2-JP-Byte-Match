#include "wkc2.h"
extern "C" int fn_00b78d00(void*, u16*, u16*, u16*, u16*, float*, float*, float*, float*); struct Hh { u32 m_0; void* m_4; };
void f(Hh* h, u32* a, u32* b, u32* c, u32* d, float* e, float* g) { u16 z; u16 w; u16 y; u16 x; float n, m; float v[4]; fn_00b78d00(h->m_4, &x, &y, &z, &w, &n, &m, v, v); *a = x; *b = y; *c = z; *d = w; *e = n; *g = m; }
// as ._Z1fP2HhPjS1_S1_S1_PfS2_ 00b55a8c
