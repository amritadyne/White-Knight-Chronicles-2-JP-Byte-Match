#include "wkc2.h"
extern "C" struct S { u32 z[2]; int k; }; struct E { int k; void (*f)(S*, bool*); }; extern "C" { extern E g_00140788_0[]; } extern "C" { void fn_00140788(S* s, bool* r) { int k = s->k; *r = 1; const E* e = &g_00140788_0[0]; for (int c = e->k; c; c = (++e)->k) if (k == c) { e->f(s, r); return; } *r = 1; } }
