extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct O; struct H; union V { struct { u32 x, y, z, w; }; float f[4]; u32 u[4]; };
typedef __attribute__((altivec(vector__))) float V4;
struct Hd { short a, b; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; };
extern "C" void* fn_00c62684(H*, u32); extern "C" void* fn_00b32654(O*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V* fn_00b5b494(void*, void*); extern "C" V* fn_00b5b4bc(void*, void*);
struct O { int x[3]; int cur; int y; int beg; bool b; }; struct H { O* o; };
struct Pk : Hd { int h; };
void f(H* h, int id, void* s, int n, void* k) { Pk* p = (Pk*)fn_00c62684(h, 32); int z; int r = fn_00b63268(s, fn_00b63210(s, k), &z); n += z; p->a = 13; p->b = 16; p->u.s.c = 32; p->u.s.d = 0; p->u.s.e = r; p->u.s.g = n; p->h = id; O* o = h->o; o->cur = o->beg + 32; o->b = false; }
// as ._Z1fP1HiPviS1_ 00b02a2c
