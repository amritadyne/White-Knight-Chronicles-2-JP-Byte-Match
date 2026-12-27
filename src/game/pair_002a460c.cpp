#include "wkc2.h"
struct Bf { int p[4]; }; extern "C" { int fn_00bc6180(Bf*, void*); int fn_00bc60e0(Bf*); int fn_00bc61d0(Bf*, int); void* fn_00282d60(Bf*);
extern "C" int fn_002a460c(void* a) { Bf b; fn_00bc6180(&b, a); u8* p = (u8*)fn_00282d60(&b); if (p == 0 || fn_00bc60e0(&b) <= 1) return fn_00bc61d0(&b, 0); return fn_00bc61d0(&b, p[4048]); } }
