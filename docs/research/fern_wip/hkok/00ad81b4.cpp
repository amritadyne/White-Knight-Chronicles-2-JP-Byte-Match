extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG { u32 z[2]; struct Al* al; u32 z2[3]; u32 fl; }; extern SG sg __asm__("lbl_SG");
struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct M { u64 z[5]; };
struct T { u64 z[7]; M m; }; struct X { u64 z[25]; u64 v; };
u64 f(T* t, X* x) { if (!likely(fn_00c5f334(t)) || !likely(fn_00c5eb70(x))) return 0; u64 r; fn_00adfe40(&t->m); r = x->v; fn_00adfd88(&t->m); return r; }
// as ._Z1fP1TP1X 00ad81b4
