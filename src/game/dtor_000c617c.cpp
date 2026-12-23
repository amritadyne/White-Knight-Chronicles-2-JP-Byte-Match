#include "wkc2_ref.h"

extern "C" u32 fn_00bc47f0(void*, int);
struct T_000c617c { bool a; char p[11]; Ref<1> r; u32 h; };
extern "C" void fn_000c617c(T_000c617c* t, const Ref<1>& o) { Ref<1>& r = t->r; r = o; RefItem* e = r.p->e; t->h = fn_00bc47f0((char*)*(int*)e->a.p + e->k, 0); t->a = false; }
// as .fn_000c617c 000c617c
