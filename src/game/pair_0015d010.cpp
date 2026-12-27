#include "wkc2.h"
#include "wkc2.h"
struct S; struct VT5 { char z[156]; u8 (*f)(S*, S*); }; struct S { VT5* vt; char z[48]; void* a; void* b; };
extern "C" { static u8 __attribute__((noinline)) stub_0015ca04(S* p0, S* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { u8 fn_001ad004(void*, void*); u8 fn_0020cbe8(void*, void*); }
extern "C" int fn_0015d010(S* s, S* t) { if (stub_0015ca04(s, t) && (!s->a || fn_001ad004(s->a, t->a)) && (!s->b || fn_0020cbe8(s->b, t->b))) return s->vt->f(s, t); return 0; }
