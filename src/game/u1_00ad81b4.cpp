extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG_00ad81b4 { u32 z[2]; struct Al_00ad81b4* al; u32 z2[3]; u32 fl; }; extern SG_00ad81b4 sg __asm__("lbl_SG");
struct Al_00ad81b4 { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct M_00ad81b4 { u64 z[5]; };
struct T_00ad81b4 { u64 z[7]; M_00ad81b4 m; }; struct X_00ad81b4 { u64 z[25]; u64 v; };
u64 f_00ad81b4(T_00ad81b4* t, X_00ad81b4* x) { if (!likely(fn_00c5f334(t)) || !likely(fn_00c5eb70(x))) return 0; u64 r; fn_00adfe40(&t->m); r = x->v; fn_00adfd88(&t->m); return r; }
// as ._Z10f_00ad81b4P10T_00ad81b4P10X_00ad81b4 00ad81b4
