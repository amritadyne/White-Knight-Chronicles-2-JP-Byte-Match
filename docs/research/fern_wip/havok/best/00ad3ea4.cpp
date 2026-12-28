#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG { u32 z[2]; struct Al* al; u32 z2[3]; u32 fl; }; extern SG sg __asm__("lbl_SG");
struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct T; struct X { u32 z[2]; T* t; X* nx; u32 z2[8]; u8 q[32]; u32 fl; u32 w84; bool is() { return (fl & 0x80) != 0; } void cl(); };
struct M { u64 z[5]; };
extern "C" { void fn_00aca3e8(void*); void fn_00acf114(void*, int); void fn_00ae268c(void*); }
inline void X::cl() { fn_00acf114(q, 0); }
static inline bool rm(X** h, X* x) { if (unlikely(x == 0)) return false; X* const y = x; X** p = h; while (*p != x && *p != 0) p = &(*p)->nx; if (*p != 0) { X* n = x->nx; *p = n; x->nx = 0; return true; } return false; }
static inline void push(X** h, X* x) { x->nx = *h; *h = x; }
struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };
extern "C" { static __attribute__((noinline)) Al* fn_00acf1b0(T* a0) { Al* r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
struct T { u64 z[2]; M m; u32 z2[128]; X* fr; X* l; int n; bool rem(X* x) { return rm(&l, x); } bool rem2(X* x) { bool k = rm(&l, x); return k; } void rel(X* x) { push(&fr, x); } void lock() { fn_00adfe40(&m); } void unlock() { fn_00adfd88(&m); } void fin(X* x, u32 c = 0x10300003) { fn_00acf1b0(this)->v1(x, c, 0, 0); } };
void f(T* t, X* x) { if (unlikely(x == 0)) return; X* w = x; M* m = &t->m; fn_00adfe40(m); bool k = t->rem(w); if (likely(k)) { fn_00acf114(w->q, 0); t->n = t->n - 1; if (unlikely((w->fl & 0x80) != 0)) { fn_00ae268c(w); t->fin(w); } else { w->w84 = 0; w->t = t; t->rel(w); } } fn_00adfd88(m); }
// as ._Z1fP1TP1X 00ad3ea4
