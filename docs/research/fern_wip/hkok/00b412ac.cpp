extern "C" void stub_any();
#include "wkc2.h"
typedef vector float vf;
static inline void cp(vf* q, vf* p, u32 n) { for (u32 i = 0; i < n; i++) q[i] = p[i]; }
struct S { vf c[128]; bool d; vf e[128]; inline void st(u32 s, u32 n, vf* p) { if (n) { cp(&e[s], p, n); } d = true; } }; struct T { char x[720]; S s; }; struct H { u16 x[3]; u16 n; u32 s; }; struct D { int x; vf* p; };
void f(T* t, H* h, D* d) { t->s.st(h->s, h->n >> 4, d->p); }
// as ._Z1fP1TP1HP1D 00b412ac
