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

struct Cu_00ae4970 { u8 b0, b1; u16 h; u32 w4; int w8; u32 z[6]; };
struct R_00ae4970 { u32 z; const char* p4; u32 w8; u8 b12; bool b13; int w16, w20; Cu_00ae4970 cu; u32 w60; void* w64; }; struct Ou_00ae4970 { bool b0; bool b1; void* w4; };
extern "C" { static __attribute__((noinline)) bool stub_fn_00ae3b84(R_00ae4970* a) { bool r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; } static __attribute__((noinline)) void stub_fn_00ae3bac(R_00ae4970* a) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } static __attribute__((noinline)) void stub_fn_00ae4680(Cu_00ae4970* a, const void* b, int c) { __asm__ volatile("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
struct R_tw_00ae4970 : R_00ae4970 {}; struct Ou_tw_00ae4970 : Ou_00ae4970 {};
static inline bool en(R_00ae4970* r) { return r->p4 == 0 || stub_fn_00ae3b84(r); }
static inline bool en2(R_00ae4970* r) { if (r->p4 == 0) return true; return stub_fn_00ae3b84(r); }
static inline bool en3(R_00ae4970* r) { bool x = true; if (r->p4 != 0) x = stub_fn_00ae3b84(r); return x; }
static inline bool en4(R_00ae4970* r) { if (r->p4 != 0) return stub_fn_00ae3b84(r); return true; }
static inline bool mo(R_00ae4970* r) { return r->p4 != 0 && !stub_fn_00ae3b84(r); }
static inline bool mo2(R_00ae4970* r) { if (r->p4 == 0) return false; return !stub_fn_00ae3b84(r); }
static inline bool mo3(R_00ae4970* r) { bool x = false; if (r->p4 != 0) x = !stub_fn_00ae3b84(r); return x; }

int f_00ae4970(R_00ae4970* r, Ou_00ae4970* o) { const char* p = r->p4; if (p == 0) return 0; u8 e = stub_fn_00ae3b84(r); if (e) return 0; Cu_00ae4970* c = &r->cu; r->w16 = r->w20; stub_fn_00ae4680(&r->cu, (const void*)(r->w16 + (u32)p), r->b12); r->w60 = e; bool k = (c->h >> 14) & 1; r->b13 = 1; r->w20 = r->w16 + c->w4; if (k) stub_fn_00ae3bac(r); if (o != 0) { o->b0 = c->w8 != 0; o->b1 = k; o->w4 = r->w64; } return 1; }
// as ._Z10f_00ae4970P10R_00ae4970P11Ou_00ae4970 00ae4970
