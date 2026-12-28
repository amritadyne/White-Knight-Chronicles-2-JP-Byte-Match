#include "wkc2.h"
struct O { char p[4284]; int st; }; struct G { char p[120]; O* o; }; struct K { u32 z; u32 k; }; struct S { char p[116]; char m[4]; }; extern "C" { extern G* g_00811cec_0; extern G* g_00811cec_1; extern u32 g_00811cec_2; bool fn_000438ac(void*, u32); void fn_000210fc(void*, u32); void fn_00bc5350(O*, int, void*, int, int, int); }
extern "C" {
extern "C" int fn_00811cec(S* s, int a, void* m, K* k) { if (!m) return 1; O* o = g_00811cec_0->o; if (fn_000438ac(m, k->k)) { fn_000210fc(g_00811cec_1->o, g_00811cec_2); fn_00bc5350(o, 0, s->m, 1, 1, 1); } return o->st == 0 ? 4 : 3; }
}
