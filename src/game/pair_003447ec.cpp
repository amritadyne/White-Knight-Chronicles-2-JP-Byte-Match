#include "wkc2.h"
extern "C" { int fn_0003f9e4(void*); void fn_00bc5340(void*); void fn_00652bd8(void*, int); void fn_00bc53f0(int); struct O { char p[6048]; u64 r; }; extern struct G { char p[32]; void* a; char q[84]; O* b; }* g_003447ec_0; }
extern "C" {
extern "C" int fn_003447ec(void* s) { int r = fn_0003f9e4(s); O* b = g_003447ec_0->b; void* a = g_003447ec_0->a; if (r == 0) { if (b) { b->r &= 0x7fffffffffffffffULL; fn_00bc5340(b); } if (a) fn_00652bd8(a, 2); fn_00bc53f0(0); } return 1; }
}
