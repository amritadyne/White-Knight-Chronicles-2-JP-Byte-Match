extern "C" void stub_any();
#include "wkc2.h"
struct V4 { u32 a[4]; }; struct Cb { int x[2]; u32* p; inline void w(u32 a, u32 b) { u32* q = p; q[0] = a; p = q + 2; q[1] = b; } inline void v4(const void* s) { __builtin_memcpy(p, s, 16); p += 4; } }; struct M { int x[2]; Cb b; }; struct C { int x[2]; M* m; }; struct T { char x[3488]; u32 a[4]; u32 b[4]; };
void f(T* t, C* c) { Cb* b = &c->m->b; b->w(0x141efc, 0); b->v4(t->a); b->w(0x141efc, 1); b->v4(t->b); }
// as ._Z1fP1TP1C 00b415c8
