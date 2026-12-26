extern "C" void stub_any();
#include "wkc2.h"
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00bcdf30(u32, u32); }
static inline void CK(bool b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct Mx { int m[6]; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } }; struct G { u32 a, b, c, d; int x[2]; Mx m; bool ok; void* (*cb)(u32, u32); }; extern G g __asm__("lbl_G");
void* f(u32 n, u32 a) { CK(g.ok); g.m.lk(); u32 k = g.c + n; u32 dd = g.d; g.b++; g.c = k; if (dd < k) g.d = k; g.m.ul(); return g.cb ? g.cb(n, a) : fn_00bcdf30(a, n); }
// as ._Z1fjj 00b2e4dc
