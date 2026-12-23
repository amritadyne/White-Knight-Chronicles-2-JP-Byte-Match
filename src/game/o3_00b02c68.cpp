extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct O_00b02c68; struct H_00b02c68; union V_00b02c68 { struct { u32 x, y, z, w; }; float f[4]; u32 u[4]; };
typedef __attribute__((altivec(vector__))) float V4;
struct Hd_00b02c68 { short a, b; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; };
extern "C" void* fn_00c62684(H_00b02c68*, u32); extern "C" void* fn_00b32654(O_00b02c68*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V_00b02c68* fn_00b5b494(void*, void*); extern "C" V_00b02c68* fn_00b5b4bc(void*, void*);
struct O_00b02c68 { int x[3]; int cur; int y; int beg; bool b; }; struct H_00b02c68 { O_00b02c68* o; };
struct Pk_00b02c68 : Hd_00b02c68 { V_00b02c68 v; };
void f_00b02c68(H_00b02c68* h, void* a, void* b) { Pk_00b02c68* p = (Pk_00b02c68*)fn_00c62684(h, 32); V_00b02c68* v = fn_00b5b494(a, b); p->u.i.v = 0; p->a = 14; p->b = 16; for (int i = 0; i < 4; i++) p->v.u[i] = v->u[i]; O_00b02c68* o = h->o; o->cur = o->beg + 32; o->b = false; }
// as ._Z10f_00b02c68P10H_00b02c68PvS1_ 00b02c68
