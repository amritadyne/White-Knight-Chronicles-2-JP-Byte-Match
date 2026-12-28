#include "wkc2.h"
struct Bs_001c6394 { Bs_001c6394() __asm__("fn_0003305c");  virtual void k(); u32 z_[3]; };
struct Rc_001c6394 { volatile int n; }; struct P_001c6394 { Rc_001c6394* p; P_001c6394(const P_001c6394& o) : p(o.p) { if (p) { p->n = p->n + 1; (void)p->n; } } };
struct D_001c6394 : Bs_001c6394 { P_001c6394 a, b; u32 c; u16 d; D_001c6394(const P_001c6394& x, const P_001c6394& y); virtual void k(); };
D_001c6394::D_001c6394(const P_001c6394& x, const P_001c6394& y) : a(x), b(y), c(0), d(0) {}
