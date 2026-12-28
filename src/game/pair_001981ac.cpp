#include "wkc2.h"
struct E { char p[140]; }; struct Vc { E* p; u32 n, a, b; }; struct S { u32 z[2]; Vc v; u32 a24, y; char m[96]; u32 a128, a132, a136; }; extern "C" { void fn_0018ae24(E*); void fn_00085244(S*); void fn_0018fa30(void*); }
extern "C" {
extern "C" void fn_001981ac(S* s) { Vc* v = &s->v; E* e = v->p; if (e) { for (u32 n = v->n; n; n--) { fn_0018ae24(e); e++; } } v->p = 0; v->n = 0; v->a = 0; v->b = 0; fn_00085244(s); s->a24 = 0; fn_0018fa30(s->m); *(float*)&s->a132 = 0.0f; s->a136 = 0; s->a128 = 0; }
}
