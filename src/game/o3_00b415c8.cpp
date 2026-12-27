extern "C" void stub_any();
#include "wkc2.h"
struct V4_00b415c8 { u32 a[4]; }; struct Cb_00b415c8 { int x[2]; u32* p; inline void w(u32 a, u32 b) { u32* q = p; q[0] = a; p = q + 2; q[1] = b; } inline void v4(const void* s) { __builtin_memcpy(p, s, 16); p += 4; } }; struct M_00b415c8 { int x[2]; Cb_00b415c8 b; }; struct C_00b415c8 { int x[2]; M_00b415c8* m; }; struct T_00b415c8 { char x[3488]; u32 a[4]; u32 b[4]; };
void f_00b415c8(T_00b415c8* t, C_00b415c8* c) { Cb_00b415c8* b = &c->m->b; b->w(0x141efc, 0); b->v4(t->a); b->w(0x141efc, 1); b->v4(t->b); }
// as ._Z10f_00b415c8P10T_00b415c8P10C_00b415c8 00b415c8
