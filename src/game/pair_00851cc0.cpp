#include "wkc2.h"
struct K1 { char p[9]; u8 k; }; struct P { u32 z; u32 id; u32 y[2]; void* n; }; struct S { char p[1472]; u8 k; }; struct S1 { char p[36]; void* a36; char q[36]; void* a76; char r[176]; void* a256; void* a260; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[60]; char* a60; char r[44]; S0* o; S1* get() { return o ? o->s : 0; } }; extern "C" extern G* g_00851cc0_0; extern "C" { extern const u8 g_00851cc0_1[]; extern const char g_00851cc0_2[]; K1* fn_00bc82c0(void*, u32, int); void fn_00bc9740(char*); void fn_00bc9750(char*, void*, const char*); bool fn_00bc9760(char*, int); }
extern "C" {
extern "C" int fn_00851cc0(S* s, P* p) { if (!p || s->k == 8) return 0; void* m = g_00851cc0_0->o->s->a76; if (!m) return 0; K1* e = fn_00bc82c0(m, p->id, 1); if (!e || e->k != g_00851cc0_1[s->k]) return 0; if (!p->n) return 1; char l[520]; fn_00bc9740(l); fn_00bc9750(l, p->n, g_00851cc0_2); return fn_00bc9760(l, 0); }
}
