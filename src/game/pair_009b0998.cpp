#include "wkc2.h"

#define RT E*
struct E { char p[28]; int k; char q[12]; int n; };
struct K { char p[36]; int k; };
struct L { E e[16]; int h, z, n; RT first() { if (h < 0 || !n) return 0; return (RT)&e[h]; } RT next(E* p) { if (p->n < 0) return 0; return (RT)&e[p->n]; }  u32 get(const K* k, E** o, u32 m) { L* l = this; u32 c = 0; for (E* e = (E*)l->first(); e && (u32)c < m; e = (E*)l->next(e)) { if (e->k == k->k) { o[c++] = e; } } return c; } };
struct S { char p[972]; L l; };
extern "C" u32 fn_009b0998(S* s, const K* k, E** o, u32 m) { return s->l.get(k, o, m); }
