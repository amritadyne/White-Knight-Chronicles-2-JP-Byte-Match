extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG_00ad6c34 { u32 z[2]; struct Al_00ad6c34* al; u32 z2[3]; u32 fl; }; extern SG_00ad6c34 sg __asm__("lbl_SG");
struct Al_00ad6c34 { virtual void v0(); virtual void v1(void*, u32, int, int); };
extern "C" { static __attribute__((noinline)) void* stub_fn_00ad404c(void* a0, int a1, void* a2) { void* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
struct M_00ad6c34 { u64 z[5]; };
struct X_00ad6c34 { u32 z[3]; X_00ad6c34* nx; };
struct LX_00ad6c34 { X_00ad6c34* hd; void push(X_00ad6c34* n) { n->nx = hd; hd = n; } X_00ad6c34* pop() { X_00ad6c34* x = hd; if (x) { hd = x->nx; x->nx = 0; } return x; } };
struct T_00ad6c34 { u64 z[2]; M_00ad6c34 m; u32 z2[129]; LX_00ad6c34 l; };
void f_00ad6c34(T_00ad6c34* t) { fn_00adfe40(&t->m); while (X_00ad6c34* x = t->l.pop()) { fn_00adfd88(&t->m); fn_00aca6b4(stub_fn_00ad404c(t, 0, x), 0); fn_00adfe40(&t->m); } fn_00adfd88(&t->m); }
// as ._Z10f_00ad6c34P10T_00ad6c34 00ad6c34
