#include "wkc2.h"
struct Bf { int p[4]; }; struct Q { char p[45444]; u8 v; }; struct P { char p[64]; Q* q; }; extern "C" { int fn_00bc6180(Bf*, void*); int fn_00bc60e0(Bf*); int fn_00bc61d0(Bf*, int);
static P* __attribute__((noinline)) stub_00282d60(Bf* b) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(b)); return r; }
extern "C" int fn_0028378c(void* a) { Bf b; fn_00bc6180(&b, a); P* p = stub_00282d60(&b); if (p == 0 || fn_00bc60e0(&b) <= 0) return fn_00bc61d0(&b, 0); return fn_00bc61d0(&b, p->q->v); } }
