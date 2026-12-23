#include "wkc2_ref.h"

extern void* G_h;
extern "C" void fn_00bc4790(void*, void*);
static inline void play(void* g, const Res& r) { fn_00bc4790(g, r.p); }
struct T { char p[312]; void* m; };
extern "C" void fn_000ccfd4(T* t) { if (t->m) play(G_h, Res(t->m)); }
// as .fn_000ccfd4 000ccfd4
