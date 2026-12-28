#include "wkc2.h"
struct E { u32 a; u16 k; }; struct M { u32 z; u32 a4; u32 z2; int w; u32 z3; E t[3]; }; struct S { char p[116]; short n; char q[1366]; M* m; }; struct S1b { char p[272]; void* c; }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; }; extern "C" { extern Gb* g_00851634_0; void fn_00bc8ce0(void*, int); void fn_00bc8eb0(void*, u32, u32, int, int, int, int); void fn_00bc95a0(void*, u32, u32); }
extern "C" {
extern "C" void fn_00851634(S* s) { void* c = g_00851634_0->o->s->c; if (!s->m) return; int n = s->n + 1; fn_00bc8ce0(c, n * s->m->w); fn_00bc8eb0(c, s->m->a4, n, 0, 0, 0, 0); for (int i = 0; i < 3; i++) if (s->m->t[i].a) fn_00bc95a0(c, s->m->t[i].a, s->m->t[i].k * n); }
}
