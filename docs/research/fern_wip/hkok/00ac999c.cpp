extern "C" void stub_any();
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
struct M { u64 z[5]; }; struct T { u32 z[4]; M m; T* nx; void* d; u32 z4; void* p; };
extern "C" { bool fn_00c5eb48(T*); void fn_00adfe40(M*); void fn_00adfd88(M*); }
struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };
struct Lr { M& m; Lr(M& a) : m(a) { fn_00adfe40(&m); } ~Lr() { fn_00adfd88(&m); } };
void f(T* t, void* v) { fn_00c5eb48(t); Lk l(&t->m); if (t->p == 0) t->p = v; else if (v == 0) t->p = v;  }
// as ._Z1fP1TPv 00ac999c
