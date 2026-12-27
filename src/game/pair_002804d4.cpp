#include "wkc2.h"
struct R { char p[152]; int a, b, c; void set(int x, int y, int z) { a = x; b = y; c = z; } }; struct T { int a, b; int z[4]; int c; }; struct S { char p0[60]; int k; void* p; char q[3788]; T t; };extern "C" { static R* __attribute__((noinline)) stub_00280248(void* p0, int p1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void fn_002804d4(S* s) { if (s->p) { R* r = stub_00280248(s->p, s->k); T* t = &s->t; if (r) { int x = t->b, y = t->a; r->a = x; r->b = t->c; r->c = y; } } }
