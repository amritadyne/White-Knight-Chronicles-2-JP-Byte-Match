extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG { u32 z[2]; struct Al* al; u32 z2[3]; u32 fl; }; extern SG sg __asm__("lbl_SG");
struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct T; struct X { u32 z[2]; T* t; X* nx; u32 z2[8]; u8 q[32]; u32 fl; u32 w84; };
struct M { u64 z[5]; };
static inline bool rm(X** h, X* x) { X* y = x; X** p = h; while (*p != y && *p != 0) p = &(*p)->nx; if (*p == 0) return false; *p = x->nx; x->nx = 0; return true; }
static inline void push(X** h, X* x) { x->nx = *h; *h = x; }
struct T { u64 z[2]; M m; u32 z2[128]; X* fr; X* l; int n; };
extern "C" { void fn_00aca3e8(void*); void fn_00acf114(void*, int); void fn_00ae268c(void*); }
extern "C" { static __attribute__((noinline)) Al* fn_00acf1b0(T* a0) { Al* r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
void f(T* t, X* x) { if (likely(x != 0)) { fn_00adfe40(&t->m); if (unlikely(!rm(&t->l, x))) ; else { fn_00acf114(x->q, 0); t->n--; if (unlikely(x->fl & 0x80)) { fn_00ae268c(x); fn_00acf1b0(t)->v1(x, 0x10300003, 0, 0); } else { x->w84 = 0; x->t = t; push(&t->fr, x); } } fn_00adfd88(&t->m); } }
// as ._Z1fP1TP1X 00ad3ea4
