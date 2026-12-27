#include "wkc2.h"
struct O; struct C { void (*g)(O*); void (*r)(O*); void rel(O* o) { r(o); } }; struct O { C* c; void rel() { c->r(this); } }; struct H { O* p; };extern "C" { static O* __attribute__((noinline)) stub_009ba8d4(void* p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" void fn_009ba924(H* h, const H* o) { O* p = h->p; if (p) { p->c->rel(p); h->p = 0; } if (o->p) h->p = stub_009ba8d4(o->p); }
