#include "wkc2.h"
struct K7_00a5ec70 { int a[7]; }; struct Kk_00a5ec70 { K7_00a5ec70 a, b; u8 m_56; };
extern "C" { int fn_00bc80a0(void*, int, u32); void fn_00a41a38(void*, const char*, const char*, int); }
int f_00a5ec70(Kk_00a5ec70* k, u32 n) { if (!k || n < 92) return -21; fn_00bc80a0(k, 0, 92); fn_00a41a38(k, (char*)k + 92, (char*)k + n, 1); k->a.a[3] += 92; k->b = k->a; k->m_56 = 1; return 0; }
// as ._Z10f_00a5ec70P11Kk_00a5ec70j 00a5ec70
