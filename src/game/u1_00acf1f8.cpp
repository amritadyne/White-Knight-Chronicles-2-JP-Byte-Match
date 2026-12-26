extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while ((!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while ((!cas(p, o, o | f))); }
static inline bool casb(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct Av_00acf1f8 { volatile u32 v; u32 get() const { u32 r = v; __isync(); return r; } };
struct T_00acf1f8 { u32 z[89]; bool b; Av_00acf1f8 w360, w364; u32 z2[39]; Av_00acf1f8 w524; };
int f_00acf1f8(T_00acf1f8* t) { if (t->w360.get()) return 0; return t->w524.get() != 0 || t->b || t->w364.get() == 0; }
// as ._Z10f_00acf1f8P10T_00acf1f8 00acf1f8
