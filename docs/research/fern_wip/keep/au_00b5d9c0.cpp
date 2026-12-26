extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_01058cc8(void*, void*);
struct T { int x[4]; int a16; int y[7]; int a48, a52, a56, a60; int z; T* self; int a72; char* rel(int o) { return (char*)this + o; } }; struct D { u32 a; int b; u32 c; int d; };
void f(T* t, D* d) { if (t->self != t) { t->self = t; fn_01058cc8(t, &t->a72); } int b = t->a16; d->a = b + t->a72 + t->a48; d->b = t->a52; d->c = (u32)(t->rel(b) + t->a56); d->d = t->a60; }
// as ._Z1fP1TP1D 00b5d9c0
