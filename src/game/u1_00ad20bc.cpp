extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG_00ad20bc { u32 z[2]; struct Al_00ad20bc* al; u32 z2[3]; u32 fl; }; extern SG_00ad20bc sg __asm__("lbl_SG");
struct Al_00ad20bc { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct M_00ad20bc { u64 z[5]; };
struct X_00ad20bc { X_00ad20bc* nx; u32 z[51]; u32 st; };
struct LX_00ad20bc { X_00ad20bc* hd; void push(X_00ad20bc* n) { n->nx = hd; hd = n; } X_00ad20bc* pop() { X_00ad20bc* x = hd; if (x) { hd = x->nx; x->nx = 0; } return x; } };
struct T_00ad20bc { u64 z[15]; M_00ad20bc m; u32 z2[95]; LX_00ad20bc l; };
X_00ad20bc* f_00ad20bc(T_00ad20bc* t, X_00ad20bc* n) { T_00ad20bc* s = t; if (unlikely(sg.fl & 1)) fn_00ad8d6c(n); n->st = 1; fn_00adfe40(&t->m); s->l.push(n); fn_00adfd88(&t->m); fn_00acaa14(n, 1, 0); return n; }
// as ._Z10f_00ad20bcP10T_00ad20bcP10X_00ad20bc 00ad20bc
