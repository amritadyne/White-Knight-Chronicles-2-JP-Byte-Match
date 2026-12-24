extern "C" void stub_any();
#include "wkc2.h"
typedef vector float vf;
static inline void cp(vf* q, vf* p, u32 n) { for (u32 i = 0; i < n; i++) q[i] = p[i]; }
struct S_00b412ac { vf c[128]; bool d; vf e[128]; inline void st(u32 s, u32 n, vf* p) { if (n) { cp(&e[s], p, n); } d = true; } }; struct T_00b412ac { char x[720]; S_00b412ac s; }; struct H_00b412ac { u16 x[3]; u16 n; u32 s; }; struct D_00b412ac { int x; vf* p; };
void f_00b412ac(T_00b412ac* t, H_00b412ac* h, D_00b412ac* d) { t->s.st(h->s, h->n >> 4, d->p); }
// as ._Z10f_00b412acP10T_00b412acP10H_00b412acP10D_00b412ac 00b412ac
