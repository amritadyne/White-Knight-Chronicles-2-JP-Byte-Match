#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" { int fn_00bc5060(void*); int fn_00bc5070(void*); void fn_000f3f20(); void fn_000f3e6c(); void fn_000f3ec4(); } struct L { void (*a)(); void (*b)(); void (*c)(); int d[1]; }; extern "C" int fn_000f4394() { L l; if (fn_00bc5060(&l) != 0) return 0; l.a = fn_000f3e6c; l.b = fn_000f3ec4; l.c = fn_000f3f20; return !id(fn_00bc5070(&l) != 0); }
