#include "wkc2.h"
struct V { int t, v; }; struct R { char p[24]; int v[5]; char q[16]; }; struct Set { char p[4]; R* r; char q[4]; }; struct Mg { char p[4]; u16 cur; char q[2]; u8 b; char r[43]; int n; Set* s; char t[8]; int n2; Set* s2; }; extern Mg* g_014faad8; extern "C" int fn_00041b4c(V*);
extern "C" int fn_0044c338(V* a, int n) { Mg* m = g_014faad8; Set* s = m->b ? &m->s2[m->n2] : &m->s[m->n]; if (!s->r) return 0; R* r = &s->r[m->cur]; for (int i = 0; i < n && i < 5; i++) r->v[i] = fn_00041b4c(a++); return 1; }
