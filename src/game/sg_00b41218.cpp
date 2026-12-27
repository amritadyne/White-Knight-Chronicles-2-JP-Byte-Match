#include "wkc2.h"
struct Vp_00b41218 { u16 x, y, w, h; float n, f; float s[4], o[4]; }; struct Dx_00b41218 { char z[16]; Vp_00b41218 v; };
extern "C" { static void __attribute__((noinline)) stub_00b40d28(void*, void*, u16, u16, u16, u16, float, float, const float*, const float*) { __asm__ volatile ("" : : : "memory"); } }
void f_00b41218(void* d, Dx_00b41218* v, void* c) { Vp_00b41218* p = &v->v; stub_00b40d28(d, c, p->x, p->y, p->w, p->h, p->n, p->f, p->s, p->o); }
// as ._Z10f_00b41218PvP11Dx_00b41218S_ 00b41218
