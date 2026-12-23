#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
struct A0 { int f_0; char p[12]; int f_10; char q[76]; hk_col f_60; char r[112]; hk_col f_e0; char s[128]; hk_col f_170; };
struct A2 { hk_col p; hk_col n; float d; };
static inline void sn(A2* a2, const hk_col& v) { (&a2->p)[1].v = v.v; }
static inline void se(hk_col* o, const hk_col& v) { o->v = v.v; }
static inline void sm(hk_col* o, const hk_col& a, const hk_col& b, vf4 s) { o->v = vec_madd(b.v, s, a.v); }
static inline void smf(hk_col* o, const hk_col& a, const hk_col& b, const hk_col& s) { o->v = vec_madd(b.v, vec_splat(s.v, 3), a.v); }
void fn_00e9ed44(A0* a0, A2* a1, A2* a2) { a2->d = ((float*)a1)[3]; a2->p = a1->p;  if (a0->f_0 == 1) { (&a2->p)[1].v = a0->f_60.v; } else if (a0->f_10 == 1) { smf(&(&a2->p)[1], a0->f_e0, a2->p, a1->p); } else { (&a2->p)[1].v = a0->f_170.v; } }
}
