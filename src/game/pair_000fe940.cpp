#include "wkc2.h"
struct T { int i0, i4, i8, i12; int i16; }; struct S { char p[856016]; void* q; }; extern "C" void fn_00153aa8(void*, int);extern "C" { static T* __attribute__((noinline)) stub_000f9420(void* p0, int p1) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void fn_000fe940(S* s) { T* t = stub_000f9420(s, 36); if (t) { if (s->q) fn_00153aa8(s->q, 0); t->i0 = 0; t->i4 = 0; t->i8 = 0; t->i12 = 0; t->i16 = 0; } }
