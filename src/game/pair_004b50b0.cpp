#include "wkc2.h"
struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void* v7(int); };
struct R { char z[268]; void* m; void* w; }; struct Rr { u32 z[2]; R* r; }; struct A { Rr* o; char z[16]; u32 f20; u32 ids[3]; u32 n; u32 jds[5]; u32 k; u32 f64; };
struct Gg { void* a; }; extern Gg* g_004b50b0_1; extern bool g_004b50b0_0;
extern "C" { void fn_002e8cc0(void*, void*); Ob* fn_003a0ba8(void*, u32); void* fn_003a0ea4(void*, u32); void fn_003fdc08(void*, void*); void fn_003ffe84(void*, void*); void fn_00400034(void*, void*); void fn_00403abc(void*, void*);
void fn_004b50b0(A* a) { R* r = a->o->r; g_004b50b0_0 = 0; void* m = r->m; void* w = r->w;
for (u32 i = 0; i < a->n; i++) { Ob* o = fn_003a0ba8(m, a->ids[i]); if (o) { void* q = o->v7(3); fn_00403abc(w, q); fn_00400034(w, q); } }
for (u32 i = 0; i < a->k; i++) { Ob* o = fn_003a0ba8(m, a->jds[i]); if (o) { void* q = o->v7(3); fn_00403abc(w, q); fn_003ffe84(w, q); } }
if (a->f64) { Ob* o = (Ob*)fn_003a0ea4(m, a->f64); if (o) { void* q = o->v7(3); fn_00403abc(w, q); } }
u32 id = a->f20 ? a->f20 : a->ids[0]; Ob* o = fn_003a0ba8(m, id); if (o) { void* q = o->v7(3); fn_003fdc08(w, q); fn_002e8cc0(g_004b50b0_1->a, q); } g_004b50b0_0 = 1; } }