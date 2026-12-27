#include "wkc2.h"
struct Bf { int p[4]; }; extern "C" { int fn_00bc6180(Bf*, void*); int fn_00bc60e0(Bf*); int fn_00bc61f0(Bf*); int fn_00bc62a0(Bf*, int);
static void* __attribute__((noinline)) stub_00282d60(Bf* b) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(b)); return r; }
extern "C" int fn_00284018(void* a) { Bf b; fn_00bc6180(&b, a); char* p = (char*)stub_00282d60(&b); if (p == 0 || fn_00bc60e0(&b) <= 1) return fn_00bc61f0(&b); return fn_00bc62a0(&b, *(int*)(p + 2656)); } }
