#include "wkc2.h"
extern "C" int fn_01058cc8(void*, void*);
struct T_00b5d9c0 { int x[4]; int a16; int y[7]; int a48, a52, a56, a60; u8 z; T_00b5d9c0* self; char* a72; char* rel(int o) { return (char*)this + o; } }; struct D_00b5d9c0 { u32 a; u32 b; u32 c; int d; };
void f_00b5d9c0(T_00b5d9c0* t, D_00b5d9c0* d) { if (t->self != t) { t->self = t; fn_01058cc8(t, &t->a72); } int b = t->a16; d->a = (u32)(b + t->a72 + t->a48); d->b = t->a52; d->c = (u32)(t->rel(b) + t->a56); d->d = t->a60; }
// as ._Z10f_00b5d9c0P10T_00b5d9c0P10D_00b5d9c0 00b5d9c0
