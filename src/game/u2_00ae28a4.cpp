extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
extern "C" { bool fn_00c5f30c(void*); bool fn_00c5f334(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); }
struct Mx_00ae28a4 { u32 z; inline void lk() { fn_00adfe40(this); } inline void ul() { fn_00adfd88(this); } }; struct Lk_00ae28a4 { Mx_00ae28a4& m; inline Lk_00ae28a4(Mx_00ae28a4& x) : m(x) { m.lk(); } inline ~Lk_00ae28a4() { m.ul(); } };
struct P_00ae28a4 { char z[288]; Mx_00ae28a4 m; }; struct T_00ae28a4 { u32 z[2]; P_00ae28a4* p; u32 z2[13]; s64 v; };
s64 f_00ae28a4(T_00ae28a4* t) { if (likely(fn_00c5f30c(t)) && likely(fn_00c5f334(t->p))) { Lk_00ae28a4 l(t->p->m); return t->v; } return -1; }
// as ._Z10f_00ae28a4P10T_00ae28a4 00ae28a4
