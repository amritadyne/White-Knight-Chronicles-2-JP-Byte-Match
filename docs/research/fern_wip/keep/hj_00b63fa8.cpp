#include "wkc2.h"
struct Pp; extern "C" { void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct Tn { char z[36]; Tn(Pp* p); static void* operator new(__SIZE_TYPE__ n)  { return fn_00b2e000(n); } static void operator delete(void* p, __SIZE_TYPE__ n) { fn_00b2dfdc(p, n); } }; struct Hh { Pp* p; };
Tn* f(void* t, Hh* h) { Pp* p = h->p; if (!p) return 0; return new Tn(p); }
// as ._Z1fPvP2Hh 00b63fa8
