extern "C" void stub_any();
#include "wkc2.h"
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
struct M_00aca988 { u64 z[5]; };
struct T_00aca988 { u32 z[14]; M_00aca988 m; }; struct X_00aca988 { u32 z[38]; volatile u32 st; T_00aca988* t; u32 z2[4]; s64 v; };
extern "C" void fn_00adfe40(M_00aca988*);
extern "C" void fn_00adfd88(M_00aca988*);
s64 f_00aca988(X_00aca988* x) { M_00aca988* m = &x->t->m; if (ld(&x->st) == 0) { fn_00adfe40(m); s64 r = x->v; fn_00adfd88(m); return r; } return x->v; }
// as ._Z10f_00aca988P10X_00aca988 00aca988
