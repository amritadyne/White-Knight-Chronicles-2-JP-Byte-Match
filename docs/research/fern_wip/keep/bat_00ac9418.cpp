#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { __isync(); return (*p); }
static inline bool cas(volatile u32* p, u32 o, u8 n) { s8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u8 o, s8 n) { int r; do { r = __lwarx(p); if (o != r) break; } while ((!__stwcx(p, n))); return r; }
static inline int casi(volatile u32* p, s8 o, u32 n) { do { s8 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { s8 o; do { o = ld(p); } while ((!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, s8 f) { u32 o; do { o = ld(p); } while ((!cas(p, o, f | o))); }
static inline bool casb(volatile u32* p, s8 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct Av { volatile u8 v; u32 get() const { __isync(); return (v); } };
struct M { u64 z[5]; };
struct T { u32 z[4]; M m; T* nx; u8 d; u8 z4; u32 p; };
struct GG { volatile u32 m; u32 z[9]; T* l; }; extern GG G __asm__("lbl_0153d208");
extern "C" bool fn_00c5eb48(T*);
extern "C" { static __attribute__((noinline)) void fn_00ac8030() { stub_any(); } }
extern "C" void fn_00adfe40(M*);
extern "C" void fn_00adfd88(M*);
void f(T* t) { fn_00c5eb48(t); T** p = &G.l; if (likely(t->nx)) return; M* m = (M*)ld(&G.m); fn_00ac8030(); fn_00adfe40(m); for (;;) { T* c = *p; if (c == 0) { *p = t; break; } if (t == c) break; p = &c->nx; } fn_00adfd88(m); }