#include "wkc2.h"
struct D { u32 o, z; }; struct M { int x[4]; u32 o16; int y[9]; u32 o56; }; struct E { u16 i; int x[4]; }; struct T { int x[4]; int o16; int y[8]; u16 h; u16 n; s8 z; u32 o60; inline char* b() { return (char*)this + o16; } }; struct R { s8 x; u32 n; u32 o; };
u32 f(T* t, R* r) { u32 v = 0; int q214 = r->o; E* e = (E*)((char*)t + q214 + t->o16); for (s8 k = 0; k < r->n; k++, e++) { char* p = 0; if (e->i < t->n) p = (char*)t->o16 + (u32)((char*)t + ((D*)((char*)t + t->o60 + t->o16))[e->i].o); v |= *(u32*)(p + ((M*)p)->o56 + ((M*)p)->o16 + 16); } return v; }
// as ._Z1fP1TP1R 00b5dc0c
