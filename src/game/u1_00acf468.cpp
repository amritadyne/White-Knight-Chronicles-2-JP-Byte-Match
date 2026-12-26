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
struct T_00acf468 { u32 z[90]; u32 w360; }; struct Op_00acf468 { u32 z[12]; u32 fl; u32 z2[3]; int ty; u32 z3[22]; T_00acf468* t; }; struct U_00acf468 { u16 a, b; };
extern "C" bool fn_00c5f334(T_00acf468*);
void f_00acf468(T_00acf468* t, U_00acf468 u) { if (likely(fn_00c5f334(t))) add(&t->w360, 1); }
// as ._Z10f_00acf468P10T_00acf46810U_00acf468 00acf468
