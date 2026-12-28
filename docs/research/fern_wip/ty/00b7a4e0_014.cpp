// flags: -O2
#include "wkc2.h"
extern "C" void stub_any();
struct O { u32 z[19]; u32 p76; u32 tab[7]; u32 list[8]; u32 w140, n, w148; inline void mark(u8 i) { u32 m = tab[i]; list[m & n] = i; n += 1 & m; tab[i] = 0; } };
struct H { s8 z; O o[8]; u32 tab[8]; u32 list[9]; u32 n; inline void mark(u32 i) { u32 m = tab[i]; list[m & n] = i; tab[i] = 0; n += 1 & m; } };
struct V6 { u32 a[6]; }; struct Pq { u32 z[6]; H h; }; struct T { u32 z[24]; Pq* p; char z1[504-100]; V6 v[8]; };
void f(T* h, u32 i, const V6* s) { h->v[i] = *s; H* q = &h->p->h; O& o = q->o[i]; o.p76 = &h->v[i]; o.mark(6); q->mark(i); }
// as ._Z1fP1TjPK2V6 00b7a4e0
