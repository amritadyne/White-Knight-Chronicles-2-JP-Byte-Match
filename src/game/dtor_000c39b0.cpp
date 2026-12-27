#include "wkc2_ref.h"

extern void* G_h;
extern "C" void fn_00bc4790(void*, void*);
static inline void play(void* g, Res r) { fn_00bc4790(g, r.p); }
struct T_000c39b0 { int a; void* p; };
extern "C" void fn_000c39b0(T_000c39b0* t) { if (t->p) play(G_h, Res(t->p)); }
// as .fn_000c39b0 000c39b0
