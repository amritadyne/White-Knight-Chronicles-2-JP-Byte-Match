extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct O_00b02b08; struct H_00b02b08; union V_00b02b08 { struct { u32 x, y, z, w; }; float f[4]; u32 u[4]; };
typedef __attribute__((altivec(vector__))) float V4;
struct Hd_00b02b08 { short a, b; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; };
extern "C" void* fn_00c62684(H_00b02b08*, u32); extern "C" void* fn_00b32654(O_00b02b08*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V_00b02b08* fn_00b5b494(void*, void*); extern "C" V_00b02b08* fn_00b5b4bc(void*, void*);
struct O_00b02b08 { int x[3]; int cur; int y; int beg; bool b; }; struct H_00b02b08 { O_00b02b08* o; };
struct Pk_00b02b08 : Hd_00b02b08 { V_00b02b08 v; };
void f_00b02b08(H_00b02b08* h, int id, V_00b02b08* v) { Pk_00b02b08* p = (Pk_00b02b08*)fn_00c62684(h, 32); p->u.i.e = id; p->u.i.v = 0; p->a = 15; p->b = 16; for (int i = 0; i < 4; i++) p->v.u[i] = v->u[i]; O_00b02b08* o = h->o; o->cur = o->beg + 32; o->b = false; }
// as ._Z10f_00b02b08P10H_00b02b08iP10V_00b02b08 00b02b08
