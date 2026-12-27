#include "wkc2.h"
#include "wkc2.h"
extern "C" { void* fn_00bc2f30(void*, int, u32); int fn_000704cc(int, u32, int); } struct S { S() {} int z; u32 m; u8 k; };
extern "C" int fn_003cb740(void*, S* s) { u8 t[20]; __typeof__(fn_00bc2f30(t, 255, 20)) x_0 = fn_00bc2f30(t, 255, 20); x_0; u8 n = 0; u8* p = t; for (int i = 0; 20 > i; i++) if (s->m & (1 << i)) { n += 1; *p++ = i;} s->k = t[fn_000704cc(1, n - 1, 0)]; return 1;}
