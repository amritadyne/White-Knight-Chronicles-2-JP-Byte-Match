extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern int pad0_; extern int pad1_;
struct X_00ad7ef0 { X_00ad7ef0* nx; u32 z4; u64 v; char b; };
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG_00ad7ef0 { u32 z[2]; struct Al_00ad7ef0* al; u32 z2[3]; u32 fl; }; extern SG_00ad7ef0 sg __asm__("lbl_SG");
struct Al_00ad7ef0 { virtual void v0(); virtual void v1(void*, u32, int, int); };
extern "C" { static __attribute__((noinline)) X_00ad7ef0* stub_fn_00ad2178(void* a0, X_00ad7ef0* a1) { X_00ad7ef0* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
struct M_00ad7ef0 { u64 z[5]; };
struct T_00ad7ef0 { u64 z[7]; M_00ad7ef0 m; u32 z2[108]; X_00ad7ef0* l; };
static inline bool rm(X_00ad7ef0** h, X_00ad7ef0* x) { if (likely(x != 0)) { X_00ad7ef0** p = h; for (;;) { X_00ad7ef0* c = *p; if (c == x) break; if (c == 0) return false; p = &c->nx; } if (*p == 0) return false; *p = x->nx; x->nx = 0; return true; } return false; }
void f_00ad7ef0(T_00ad7ef0* t, X_00ad7ef0* x, u64 v, char b) { if (unlikely(!fn_00c5f334(t)) || unlikely(!fn_00c5eb70(x))) return; fn_00adfe40(&t->m); if (rm(&t->l, x)) { x->v = v; x->b = b; stub_fn_00ad2178(t, x); } fn_00adfd88(&t->m); }
// as ._Z10f_00ad7ef0P10T_00ad7ef0P10X_00ad7ef0yc 00ad7ef0
