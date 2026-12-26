extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_01057a28(int); int fn_0105a008(int*); }
static __thread int tp[2]; static __thread int tv;
int f() { int r = fn_01057a28(67); switch (r) { case (int)0x80012003: return 0x8076000f; case 0: fn_0105a008(&tv); } return r; }
// as ._Z1fv 00b8b2c8
