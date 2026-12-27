#include "wkc2.h"
struct Vp { u16 x, y, w, h; float n, f; float s[4], o[4]; }; struct Dx { char z[16]; Vp v; };
static void __attribute__((noinline)) stub_00b40d28(void*, void*, u16, u16, u16, u16, float, float, const float*, const float*) { __asm__ volatile ("" : : : "memory"); }
void f(void* d, Dx* v, void* c) { Vp* p = &v->v; stub_00b40d28(d, c, p->x, p->y, p->w, p->h, p->n, p->f, p->s, p->o); }
// as ._Z1fPvP2DxS_ 00b41218
