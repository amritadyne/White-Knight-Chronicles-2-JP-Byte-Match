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
struct M_00ac8978 { u64 z[5]; };
struct GG_00ac8978 { volatile u32 m; u32 z[9]; void* p; }; extern GG_00ac8978 G __asm__("lbl_0153d208");
extern "C" { static __attribute__((noinline)) void stub_fn_00ac8030() { stub_any(); } }
extern "C" void fn_00adfe40(M_00ac8978*);
extern "C" void fn_00adfd88(M_00ac8978*);
void* f_00ac8978() { stub_fn_00ac8030(); M_00ac8978* m = (M_00ac8978*)ld(&G.m); fn_00adfe40(m); void* r = G.p; fn_00adfd88(m); return r; }
// as ._Z10f_00ac8978v 00ac8978
