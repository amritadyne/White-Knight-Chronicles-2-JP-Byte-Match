#include "wkc2.h"
struct Pp_00b63f0c; extern "C" { void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct Tn_00b63f0c { char z[36]; Tn_00b63f0c(Pp_00b63f0c* p); static void* operator new(__SIZE_TYPE__ n)  { return fn_00b2e000(n); } static void operator delete(void* p, __SIZE_TYPE__ n) { fn_00b2dfdc(p, n); } }; struct Hh_00b63f0c { u32 p; };
static inline Tn_00b63f0c* mk(Pp_00b63f0c* p) { return new Tn_00b63f0c(p); }
static inline Tn_00b63f0c* mq(Pp_00b63f0c* p) { if (!p) return 0; return new Tn_00b63f0c(p); }
static inline Tn_00b63f0c* ms(Pp_00b63f0c* p) { Tn_00b63f0c* r = 0; if (p) r = new Tn_00b63f0c(p); return r; }
Tn_00b63f0c* f_00b63f0c(void* t, Hh_00b63f0c* h) { Pp_00b63f0c* p = (Pp_00b63f0c*)h->p; Tn_00b63f0c* r = 0; if (!p) return r; r = new Tn_00b63f0c(p); return r; }
// as ._Z10f_00b63f0cPvP11Hh_00b63f0c 00b63f0c
