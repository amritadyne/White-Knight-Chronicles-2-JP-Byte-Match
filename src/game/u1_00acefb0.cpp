extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct D_00acefb0 { u8 b[16]; }; struct C_00acefb0 { u64 z[11]; u8 d[16]; };
extern "C" void fn_00ae1890(C_00acefb0*, const char*, int);
void f_00acefb0(u64* o, const char* s) { if (likely(s != 0)) { C_00acefb0 c; fn_00ae1890(&c, s, 0); __builtin_memcpy(o, c.d, 16); } else { o[1] = 0; o[0] = 0; } }
// as ._Z10f_00acefb0PyPKc 00acefb0
