#include "wkc2.h"
#include "wkc2.h"
static inline int inc(volatile int* p) { *p = *p + 1; return *p; } static inline int dec(volatile int* p) { *p = *p - 1; return *p; } struct Rf { virtual void v0(); virtual void rel(); int n; }; struct P5 { Rf* p; P5& operator=(const P5& o) { if (this != &o) { if (p) { if (dec(&p->n) == 0) p->rel(); p = 0; } p = o.p; if (p) inc(&p->n); } return *this; } }; struct E { P5 p; void* a; void* b; };
extern "C" { static E* __attribute__((noinline)) stub_0008ad74(void* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" void fn_0008d9a0(void* s, void* a, const P5* p, void* b) { E* e = stub_0008ad74(s); if (e != 0) { e->p = *p; e->a = a; e->b = b;} }
