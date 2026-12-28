#include "wkc2.h"
struct M { char p[4427]; bool f : 1; bool y : 7; }; struct T1 { char p[276]; int k; }; struct R { char p[32]; T1* a; char q[108]; void* b; char r[44]; M* c; }; struct S1 { char p[264]; void* m; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[108]; S0* o; }; extern "C" { extern R* g_002f63f0_0; extern G* g_002f63f0_1; extern const char g_002f63f0_2[]; void fn_00bc6760(void*, u8); void fn_00bc6770(void*, int); void fn_00652bd8(T1*, int); bool fn_003df344(void*, const char*); } inline bool Bl(s64 v) { return v; }
extern "C" {
extern "C" int fn_002f63f0(void* s, u8 k) { void* b = g_002f63f0_0->b; if (b) fn_00bc6760(b, k); T1* t = g_002f63f0_0->a; if (t && t->k == 1) { if (fn_003df344(g_002f63f0_1->o->s->m, g_002f63f0_2)) { M* m = g_002f63f0_0->c; if (m && Bl(m->f)) fn_00bc6770(m, 1); fn_00652bd8(t, 1); } } return 1; }
}
