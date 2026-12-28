#include "wkc2.h"
#include "wkc2.h"
struct N { N* pv; N* nx; }; struct T9 { N* a; N* hd; N* b; int n; }; struct S { char p0[8]; T9 t; char p1[44]; void* h; };
extern "C" { static u8 __attribute__((noinline)) stub_0099d960(S* p0, N* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void fn_00bcd390(void*, void*, int);
extern "C" int fn_0099dee8(S* s) { T9* t = &s->t; void* h = s->h; N* n = t->hd; while (n) { N* q = n; N* nx = q->nx; if (stub_0099d960(s, q)) fn_00bcd390(h, q, 0); n = nx; } fn_00bcd390(h, (void*)t->n, 0); return 1; }
