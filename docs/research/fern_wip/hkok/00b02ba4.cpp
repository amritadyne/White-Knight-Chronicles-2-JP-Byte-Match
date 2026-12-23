extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct O; struct H; union V { struct { u32 x, y, z, w; }; float f[4]; u32 u[4]; };
typedef __attribute__((altivec(vector__))) float V4;
struct Hd { short a, b; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; };
extern "C" void* fn_00c62684(H*, u32); extern "C" void* fn_00b32654(O*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V* fn_00b5b494(void*, void*); extern "C" V* fn_00b5b4bc(void*, void*);
struct O { int x[3]; int cur; int y; int beg; bool b; }; struct H { O* o; };
struct Pk : Hd { V v; };
void f(H* h, int id, void* a, void* b) { Pk* p = (Pk*)fn_00c62684(h, 32); V* v = fn_00b5b4bc(a, b); p->u.i.e = id; p->u.i.v = 0; p->a = 15; p->b = 16; for (int i = 0; i < 4; i++) p->v.u[i] = v->u[i]; O* o = h->o; o->cur = o->beg + 32; o->b = false; }
// as ._Z1fP1HiPvS1_ 00b02ba4
