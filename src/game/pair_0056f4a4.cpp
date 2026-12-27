#include "wkc2.h"
struct A { u8 b; char q[15]; } __attribute__((aligned(16))); struct B { int a; int z[15]; } __attribute__((aligned(16))); struct R { int a; u8 b; }; struct S { int z; void* p; }; extern "C" int fn_00571d18(void*, void*, void*, void*); 
extern "C" int fn_0056f4a4(S* s, void* k, R* o) { B b = {0}; A a = {0}; int r = 0; if (fn_00571d18(s->p, k, &b, &a)) { r = 1; o->a = b.a; o->b = a.b; } return r; }
