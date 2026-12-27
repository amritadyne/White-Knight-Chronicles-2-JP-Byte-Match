#include "wkc2.h"
struct Pp_00b63fa8; extern "C" { void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct Tn_00b63fa8 { char z[36]; Tn_00b63fa8(Pp_00b63fa8* p); static void* operator new(__SIZE_TYPE__ n)  { return fn_00b2e000(n); } static void operator delete(void* p, __SIZE_TYPE__ n) { fn_00b2dfdc(p, n); } }; struct Hh_00b63fa8 { u32 p; };
static inline Tn_00b63fa8* mk(Pp_00b63fa8* p) { return new Tn_00b63fa8(p); }
static inline Tn_00b63fa8* mq(Pp_00b63fa8* p) { if (!p) return 0; return new Tn_00b63fa8(p); }
static inline Tn_00b63fa8* ms(Pp_00b63fa8* p) { Tn_00b63fa8* r = 0; if (p) r = new Tn_00b63fa8(p); return r; }
Tn_00b63fa8* f_00b63fa8(void* t, Hh_00b63fa8* h) { Pp_00b63fa8* p = (Pp_00b63fa8*)h->p; Tn_00b63fa8* r = 0; if (!p) return r; r = new Tn_00b63fa8(p); return r; }
// as ._Z10f_00b63fa8PvP11Hh_00b63fa8 00b63fa8
