#include "wkc2.h"
struct Vv { char z[64]; }; struct Arr { char* p; int n; }; struct Src { int m_0, m_4; char* m_8; }; struct Ds { char z[280]; Arr m_280; }; extern "C" { void fn_00b2e380(void*, u32); void* fn_00b2e4dc(u32, int); }
static inline void al(Arr* a, int n) { if (a->n != n) { if (a->p) fn_00b2e380(a->p, a->n * 64); a->n = 0; a->p = 0; a->p = (char*)fn_00b2e4dc(n * 64, 16); a->n = n; } }
struct It { int a; char q[12]; __vector float v[3]; }; struct __attribute__((aligned(16))) V4 { __vector float v; V4& operator=(const V4& o) { v = o.v; return *this; } }; struct It2 { int a, b; V4 v[3]; };
void f(Ds* d, const Src* s) { int n = s->m_4; if (n == 0) return; Arr* a = &d->m_280; al(a, n); int k = s->m_4; for (int i = 0; i != k; i++) { ((It*)a->p)[i].a = ((It*)s->m_8)[i].a; } }
// as ._Z1fP2DsPK3Src 00af875c
