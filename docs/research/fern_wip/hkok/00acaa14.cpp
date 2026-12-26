#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void stub_any();
struct M { u64 z[5]; }; struct N { N* nx; int n, mx, er; };
struct L { u8 z[96]; M m; };
struct Q; typedef int (*Cb)(void*, Q*, u8, void*);
struct Q { u32 z[5]; Cb cb; void* cx; u32 z1[10]; u32 e68; u32 z2[20]; volatile u32 st; L* l; u32 z3[13]; u32 e212; N* hd; };
extern "C" { void fn_00adfe40(M*); void fn_00adfd88(M*); static __attribute__((noinline)) void fn_00aca0c8(M** a, u32* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); } void fn_00adeb80(M*); void fn_00adead4(M*); void fn_00adfc28(u32); }
static inline void lws() { __asm__ volatile("lwsync" : : : "memory"); }
static inline void iss() { __asm__ volatile("isync" : : : "memory"); }
static inline u32 xc(volatile u32* p, u32 v) { u32 o = *p; iss(); lws(); *p = v; return o; }
struct Hd { N* n; N* tk() { N* r = n; n = 0; return r; } };
static inline N* xp(N** p) { N* o = *p; *p = 0; return o; }
static inline N* xv(N* volatile* p) { N* o = *p; *p = 0; return o; }
static inline N* xw(N** p) { N* o = *p; if (o) ; *p = 0; return o; }
static inline bool wk(Q* q) { N* n = xp(&q->hd); bool r = false; while (n) { u32 e = q->e212; if (e == 0) e = q->e68; if (e != 0) n->er = e; N* x = n; if (++x->n == x->mx) r = true; n = x->nx; } return r; }
static inline void sg(Q* q) { M* m = 0; u32 c = 0; fn_00aca0c8(&m, &c); M* k = m; fn_00adfe40(k); if (wk(q)) fn_00adfc28(c); fn_00adfd88(k); }
int f(Q* q, u8 st, void* v) { M* m = &q->l->m; fn_00adeb80(m); Cb cb = q->cb; void* cx = q->cx; if ((u8)st == 1) { xc(&q->st, (u8)st); sg(q); } fn_00adead4(m); if (cb) return cb(cx, q, st, v); return 0; }
// as ._Z1fP1QhPv 00acaa14
