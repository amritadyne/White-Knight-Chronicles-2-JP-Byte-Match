#include "wkc2.h"
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00bcdf30(u32, u32); }
static inline void CK(u8 b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct Mx { int m[6]; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } };
struct Lk { Mx* m; Lk(Mx* p) : m(p) { fn_0105af08(m, 0); } ~Lk() { fn_0105af28(m); } }; struct Lr { Mx& m; Lr(Mx& p) : m(p) { fn_0105af08(&m, 0); } ~Lr() { fn_0105af28(&m); } };
typedef void* (*Cb)(u32, u32);
struct G { u32 a, b, c, d; int x[2]; Mx m; bool ok; Cb cb; inline void cnt(u32 n) { m.lk(); b++; c += n; if (d < c) d = c; m.ul(); } };
extern G g __asm__("lbl_G");
void* f(u32 n, u32 a) { CK(g.ok); g.cnt(n); return g.cb ? g.cb(n, a) : fn_00bcdf30(a, n); }
// as ._Z1fjj 00b2e4dc
