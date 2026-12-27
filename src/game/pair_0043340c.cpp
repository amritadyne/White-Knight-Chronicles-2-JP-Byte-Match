#include "wkc2.h"
struct V { u8 a[9]; __attribute__((noinline)) void z(); void cp(V* o) const { __builtin_memcpy(o, this, 9); } void cpf(const V* o) { __builtin_memcpy(a, o->a, 9); } }; struct T { char p[8]; V v; }; struct S { T* t; };
extern "C" void fn_0043340c(S* s, V* o) { s->t->v.cp(o); }
