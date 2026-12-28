#include "wkc2.h"
struct Bs_001c500c { Bs_001c500c() __asm__("fn_0003305c");  virtual void k(); u32 z_[3]; };
struct Rc_001c500c { volatile int n; }; struct P_001c500c { Rc_001c500c* p; P_001c500c(const P_001c500c& o) : p(o.p) { if (p) { p->n = p->n + 1; (void)p->n; } } };
struct D_001c500c : Bs_001c500c { P_001c500c a, b; u32 c; u16 d; D_001c500c(const P_001c500c& x, const P_001c500c& y); virtual void k(); };
D_001c500c::D_001c500c(const P_001c500c& x, const P_001c500c& y) : a(x), b(y), c(0), d(0) {}
