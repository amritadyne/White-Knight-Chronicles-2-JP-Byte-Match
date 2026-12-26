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
struct M_00aca4e8 { u64 z[5]; }; struct N_00aca4e8 { N_00aca4e8* nx; int n, mx, er; };
struct L_00aca4e8 { u8 z[96]; M_00aca4e8 m; };
struct Q_00aca4e8; typedef int (*Cb)(void*, Q_00aca4e8*, u8, void*);
struct Q_00aca4e8 { u32 z[5]; Cb cb; void* cx; u32 z1[10]; int e68; u32 z2[20]; volatile u32 st; L_00aca4e8* l; u32 z3[13]; int e212; N_00aca4e8* volatile hd; };
extern "C" { void fn_00adfe40(M_00aca4e8*); void fn_00adfd88(M_00aca4e8*); static __attribute__((noinline)) void stub_fn_00aca0c8(M_00aca4e8** a, u32* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); } void fn_00adeb80(M_00aca4e8*); void fn_00adead4(M_00aca4e8*); void fn_00adfc28(u32); }
static inline void lws() { __asm__ volatile("lwsync" : : : "memory"); }
static inline void iss() { __asm__ volatile("isync" : : : "memory"); }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
extern "C" { void fn_00ae00d0(u32, M_00aca4e8*, s64); static __attribute__((noinline)) void stub_fn_00ac9e08(Q_00aca4e8** q, u32 n, void* w, int on) { __asm__("" : : "r"(q), "r"(n), "r"(w), "r"(on)); stub_any(); } }
struct Nd_00aca4e8 { u32 nx; u32 n; u32 mx; int er; Nd_00aca4e8() {} Nd_00aca4e8(u32 k) : nx(0), n(0), mx(k), er(0) {} }; struct Wt_00aca4e8 { M_00aca4e8* m; u32 c; Nd_00aca4e8 w; Wt_00aca4e8(u32 n) { w.nx = 0; w.n = 0; w.er = 0; m = 0; c = 0; w.mx = n; } };
static inline u32 rd(const volatile u32* p) { return *p; }
static inline u64 tz() { u64 x; do { x = __mftb(); } while (unlikely((u32)x == 0)); return x; }
static inline bool tx(s64 e) { return e <= (s64)tz(); }
static inline bool tb2(s64 e) { return e <= tb(); }
static inline bool dn(Q_00aca4e8* q) { return ld(&q->st) != 0; }
static inline int or_(const int* a, const int* b) { if (*a) return *a; return *b; }
static inline int er(Q_00aca4e8* q) { if (q->e212) return q->e212; return q->e68; }
int f_00aca4e8(u32 n, Q_00aca4e8** qs, s64 to) { if (unlikely(qs == 0) || (likely(n == 1) && unlikely(*qs == 0))) return 0x8001070a; if (likely(n == 1) && dn(*qs)) return er(*qs); Wt_00aca4e8 z(n); stub_fn_00aca0c8(&z.m, &z.c); M_00aca4e8* k = z.m; fn_00adfe40(k); stub_fn_00ac9e08(qs, n, &z.w, 1); s64 e = to ? to : 0x7fffffffffffffffLL; for (;;) { if (n <= z.w.n) break; if (e <= tb()) break; fn_00ae00d0(z.c, z.m, to); } if (unlikely(n > z.w.n)) stub_fn_00ac9e08(qs, n, &z.w, 0); fn_00adfd88(k); if (unlikely(z.w.n != n)) return 0x80010704; return z.w.er; }
// as ._Z10f_00aca4e8jPP10Q_00aca4e8x 00aca4e8
