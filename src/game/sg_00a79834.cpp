#include "wkc2.h"
extern "C" { int fn_00a79834(int); int* fn_00bcdd20(); void fn_00a7995c(const u32*); void fn_00a79998(u32*); double fn_00a79920(int); }
int f_00a79834(int e) { u32 v; int m = e & 0x3e000000; if (m == 0) return 0; if (e & 0x20000000) m = (m & ~0x20000000) | 0x400; fn_00a79998(&v); v |= m; fn_00a7995c(&v); if (v & 0xf8) fn_00a79920(m); return 0; }
// as ._Z10f_00a79834i 00a79834
