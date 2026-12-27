extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b2f264> struct Ar_00b2f264 { T_00b2f264* d; int n; int cap; T_00b2f264& operator[](int i) { return d[i]; } };
struct A_00b2f264 { int z; u32 cur, end; u32 al(u32 n) { u32 p = cur; u32 q = p + n; if (q > end) { __asm__ volatile ("tw 31,1,1"); return 0; } cur = q; return p; } };
extern "C" u32 fn_00b2f264(A_00b2f264* a, u32 n, u32 al) { u32 m = a->cur % al; if (m) a->al(al - m); return a->al(n); }
// as .fn_00b2f264 00b2f264
