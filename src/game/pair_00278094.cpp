#include "wkc2.h"
#include "wkc2.h"
struct V { int a[4]; }; extern "C" { void fn_00bc6180(V*, void*); int fn_00bc60e0(V*); int fn_00bc61f0(V*, int); float fn_00bc61e0(V*); int fn_00bc6230(V*, float); }
extern "C" float sqrtf(float) __asm__("fn_00bc32b0");
extern "C" int fn_00278094(void* p) { V v; fn_00bc6180(&v, p); if (fn_00bc60e0(&v) != 1) return fn_00bc61f0(&v, 0); return fn_00bc6230(&v, sqrtf(fn_00bc61e0(&v))); }
