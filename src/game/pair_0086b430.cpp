#include "wkc2.h"
struct T { char p[404]; void* c; }; struct Q { char p[304]; T t; }; struct S { S() {} char p[36]; Q* q; char r[1440]; u8 k; char u[51]; u32 v; }; extern "C" void fn_00bc8650(void*, void*, int, int, u32, int, int, int, int, ...);
extern "C" void fn_0086b430(S* s) { T* t = &s->q->t; __typeof__(t->c) x_0 = t->c; s->v = s->k * 5000; fn_00bc8650(t, x_0, 784, 9, s->v & 0x1ffff8, 0, 0, 0, 1);}
