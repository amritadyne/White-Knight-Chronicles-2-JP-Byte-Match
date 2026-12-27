extern "C" void stub_any();
#include "wkc2.h"
typedef __attribute__((altivec(vector__))) float V4; struct V_00b02fd8 { u32 x, y, z, w; }; struct Vf_00b02fd8 { float x, y, z, w; };
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct O_00b02fd8; struct H_00b02fd8; union U_00b02fd8 { u32 v; int i; struct { short c, d; } s; float f; void* p; };
struct Hd_00b02fd8 { short a, b; U_00b02fd8 u; };
extern "C" void* fn_00c62684(H_00b02fd8*, u32); extern "C" void* fn_00b32654(O_00b02fd8*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V_00b02fd8* fn_00b5b494(void*, void*); extern "C" V_00b02fd8* fn_00b5b4bc(void*, void*);
struct O_00b02fd8 { int x[3]; int cur; int y; int beg; bool b; }; struct H_00b02fd8 { O_00b02fd8* o; };
struct Pk_00b02fd8 { short a, b; union { struct { short c, d; int e; void* p; } s; int all[7]; } u; };
void f_00b02fd8(H_00b02fd8* h, int id, void* s, int n) { u32 m = n * 4; Pk_00b02fd8* p = (Pk_00b02fd8*)fn_00c62684(h, 16); void* d = fn_00b32654(h->o, m); fn_00bc8580(d, s, m); p->u.s.c = 0; p->u.s.e = id; p->u.s.p = d; p->u.s.d = m & ~15; p->a = 20; p->b = 0; O_00b02fd8* o = h->o; o->cur = o->beg + 16; o->b = false; }
// as ._Z10f_00b02fd8P10H_00b02fd8iPvi 00b02fd8
