extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct O_00b030b0; struct H_00b030b0; union V_00b030b0 { struct { u32 x, y, z, w; }; float f[4]; u32 u[4]; };
typedef __attribute__((altivec(vector__))) float V4;
struct Hd_00b030b0 { short a, b; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; };
extern "C" void* fn_00c62684(H_00b030b0*, u32); extern "C" void* fn_00b32654(O_00b030b0*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V_00b030b0* fn_00b5b494(void*, void*); extern "C" V_00b030b0* fn_00b5b4bc(void*, void*);
struct O_00b030b0 { int x[3]; int cur; int y; int beg; bool b; }; struct H_00b030b0 { O_00b030b0* o; };
typedef Hd_00b030b0 Pk;
void f_00b030b0(H_00b030b0* h, int id, void* s, int n) { u32 m = n * 4; int z = m & ~15;  Pk* p = (Pk*)fn_00c62684(h, (z + 16) & ~15); void* d = fn_00b32654(h->o, m); fn_00bc8580(d, s, m); p->a = 19; p->u.s.e = id; p->u.s.g = (int)d; p->u.s.c = 0; p->u.s.d = 0; p->b = z; fn_00bc8580(p + 1, d, z & ~15); O_00b030b0* o = h->o; o->cur = o->beg + z + 16; o->b = false; }
// as ._Z10f_00b030b0P10H_00b030b0iPvi 00b030b0
