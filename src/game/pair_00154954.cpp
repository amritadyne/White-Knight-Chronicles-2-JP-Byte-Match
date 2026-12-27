#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" { int fn_01059fe8(void*); int fn_01059f48(void*); } struct S { char p[528]; bool on; char q[239]; int e; }; extern "C" int fn_00154954(S* s) { if (!s->on) { s->e = fn_01059fe8(s); if (s->e) return 0; } s->e = fn_01059f48(s); return !id(s->e != 0); }
