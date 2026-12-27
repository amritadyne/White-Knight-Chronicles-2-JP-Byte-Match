#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00b2decc(void*);
extern "C" void fn_00b2df78(void*);
struct H { void* p; void free() { if (p) { fn_00b2decc(p); p = 0; } } H(void* q) { p = q;  } ~H() { free(); }
 H& operator=(const H& o) { if (this != &o) { free(); p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct D_0097a290 { char p[64]; u32 f64, f68; H a, b; u32 f80, f84, f88; u16 f92; };
extern "C" void fn_0097a290(D_0097a290* t) { t->f64 = 0; t->f68 = 0; t->a = H(0); t->b = H(0);
t->f80 = 0;
t->f88 = 0;
t->f92 = 0;
}
struct D_0097a418 { char p[64]; u32 f64, f68; H a, b; u32 f80, f84, f88; u16 f92; };
extern "C" void fn_0097a418(D_0097a418* t) { t->f64 = 0; t->f68 = 0; t->a = H(0); t->b = H(0);
t->f80 = 0;
t->f88 = 0;
t->f92 = 0;
}
