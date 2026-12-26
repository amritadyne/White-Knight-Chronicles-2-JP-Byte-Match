extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
extern "C" { bool fn_00c5f30c(void*); bool fn_00c5f334(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); }
struct Mx { u32 z; inline void lk() { fn_00adfe40(this); } inline void ul() { fn_00adfd88(this); } }; struct Lk { Mx& m; inline Lk(Mx& x) : m(x) { m.lk(); } inline ~Lk() { m.ul(); } };
struct P { char z[288]; Mx m; }; struct T { u32 z[2]; P* p; u32 z2[13]; s64 v; };
s64 f(T* t) { if (likely(fn_00c5f30c(t)) && likely(fn_00c5f334(t->p))) { Lk l(t->p->m); return t->v; } return -1; }
// as ._Z1fP1T 00ae28a4
