#include "wkc2.h"
extern "C" struct Q { char p[404]; int k; }; struct S { char p0[96444]; u8 a; char p1[9]; bool b; char p2[47381]; u16 c; char p3[6]; u16 d; }; extern "C" { void fn_0004dbfc(void*, u32, int, int, u16); int fn_0079b6dc(S* s, int, Q* q) { u32 k = q->k; s->a = 0; fn_0004dbfc(q, k, 2485, 3, s->c); fn_0004dbfc(q, k, 2590, 3, s->d); s->b = 0; return 1; } }
