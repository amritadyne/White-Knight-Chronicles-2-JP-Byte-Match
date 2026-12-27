#include "wkc2.h"
struct Pp; extern "C" { void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct Tn { char z[36]; Tn(Pp* p); static void* operator new(__SIZE_TYPE__ n)  { return fn_00b2e000(n); } static void operator delete(void* p, __SIZE_TYPE__ n) { fn_00b2dfdc(p, n); } }; struct Hh { u32 p; };
static inline Tn* mk(Pp* p) { return new Tn(p); }
static inline Tn* mq(Pp* p) { if (!p) return 0; return new Tn(p); }
static inline Tn* ms(Pp* p) { Tn* r = 0; if (p) r = new Tn(p); return r; }
Tn* f(void* t, Hh* h) { Pp* p = (Pp*)h->p; Tn* r = 0; if (!p) return r; r = new Tn(p); return r; }
// as ._Z1fPvP2Hh 00b63fa8
