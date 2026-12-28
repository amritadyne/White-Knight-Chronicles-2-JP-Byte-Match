#include "wkc2.h"
struct I { u32 z; u32 id; u8 y; u8 t; }; struct M { char p[76]; void* t; }; struct S1 { char p[8]; M* m; }; struct SS { char p[108]; S1* s; }; struct Q { char p[180]; char l[4]; }; struct S { u32 z[2]; Q* q; }; extern "C" { extern SS* g_003fad14_0; I* fn_00468868(void*, u32, int); void fn_003e895c(void*, u32, int, int, int); }
extern "C" {
extern "C" void fn_003fad14(S* s) { void* t = g_003fad14_0->s->m->t; int i = 0; I* e = fn_00468868(t, i++, 1); while (e) { if (e->t == 14) fn_003e895c(s->q->l, e->id, 0, 0, 0); e = fn_00468868(t, i++, 1); } }
}
