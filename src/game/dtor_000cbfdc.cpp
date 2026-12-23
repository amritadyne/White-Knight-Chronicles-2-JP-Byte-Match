#include "wkc2_ref.h"

extern void* G_h;
extern "C" void fn_00bc4790(void*, void*);
static inline void play(void* g, Res r) { fn_00bc4790(g, r.p); }
struct T_000cbfdc { char p[304]; void* a[4]; u32 n; };
extern "C" void fn_000cbfdc(T_000cbfdc* t) { if (t->n > 1) return; void* q = t->a[t->n]; if (q) { play(G_h, Res(q)); t->n++; } }
// as .fn_000cbfdc 000cbfdc
