extern "C" void stub_any();
#include "wkc2.h"
typedef __attribute__((altivec(vector__))) float V4; struct V { u32 x, y, z, w; }; struct Vf { float x, y, z, w; };
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct O; struct H; union U { u32 v; int i; struct { short c, d; } s; float f; void* p; };
struct Hd { short a, b; U u; };
extern "C" void* fn_00c62684(H*, u32); extern "C" void* fn_00b32654(O*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V* fn_00b5b494(void*, void*); extern "C" V* fn_00b5b4bc(void*, void*);
struct O { int x[3]; int cur; int y; int beg; bool b; }; struct H { O* o; };
struct Pk { short a, b; union { struct { short c, d; int e; void* p; } s; int all[7]; } u; };
void f(H* h, int id, void* s, int n) { u32 m = n * 4; Pk* p = (Pk*)fn_00c62684(h, 16); void* d = fn_00b32654(h->o, m); fn_00bc8580(d, s, m); p->u.s.c = 0; p->u.s.e = id; p->u.s.p = d; p->u.s.d = m & ~15; p->a = 20; p->b = 0; O* o = h->o; o->cur = o->beg + 16; o->b = false; }
// as ._Z1fP1HiPvi 00b02fd8
