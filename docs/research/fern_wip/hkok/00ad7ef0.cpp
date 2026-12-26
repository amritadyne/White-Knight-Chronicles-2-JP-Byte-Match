extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern int pad0_; extern int pad1_;
struct X { X* nx; u32 z4; u64 v; char b; };
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG { u32 z[2]; struct Al* al; u32 z2[3]; u32 fl; }; extern SG sg __asm__("lbl_SG");
struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };
extern "C" { static __attribute__((noinline)) X* fn_00ad2178(void* a0, X* a1) { X* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
struct M { u64 z[5]; };
struct T { u64 z[7]; M m; u32 z2[108]; X* l; };
static inline bool rm(X** h, X* x) { if (likely(x != 0)) { X** p = h; for (;;) { X* c = *p; if (c == x) break; if (c == 0) return false; p = &c->nx; } if (*p == 0) return false; *p = x->nx; x->nx = 0; return true; } return false; }
void f(T* t, X* x, u64 v, char b) { if (unlikely(!fn_00c5f334(t)) || unlikely(!fn_00c5eb70(x))) return; fn_00adfe40(&t->m); if (rm(&t->l, x)) { x->v = v; x->b = b; fn_00ad2178(t, x); } fn_00adfd88(&t->m); }
// as ._Z1fP1TP1Xyc 00ad7ef0
// as ._Z1fP1TP1Xyc 00ad7ef0
