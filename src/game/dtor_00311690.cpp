#include "wkc2_ref.h"

extern void* G_h;
extern "C" void fn_00bc4790(void*, void*);
static inline void play(void* g, Res r) { fn_00bc4790(g, r.p); }
struct T_00311690 { char p[1012]; u32 n; char q[16]; void* a[8]; };
extern "C" void fn_00311690(T_00311690* t) { for (u32 i = 0; i < t->n; i++) play(G_h, Res(t->a[i])); }
// as .fn_00311690 00311690
