#include "wkc2.h"
#include "wkc2.h"
struct A { char n[32]; void* k; int z; void* p; }; struct S { char z[12]; A a; char z1[4]; int t; }; extern "C" { void fn_00bccd10(A*); void fn_00bccd20(A*, u32); void fn_00bccc60(A*, int); void fn_00bccc80(void*); int fn_00bccca0(void*, A*); void fn_00bcccb0(void*, const char*); }
extern "C" void fn_00991d9c(S* s, u32 b, void* p) { A* a = &s->a; fn_00bccd10(a); if (!a->k) { a->p = p; fn_00bccd20(a, b); } fn_00bccc60(a, 1); __builtin_strcpy(a->n, "effMotMngr"); fn_00bccc80(&s->t); fn_00bccca0(&s->t, a); fn_00bcccb0(&s->t, "emv_memory");}
