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
extern "C" void* fn_00bc80a0(void*, int, u32);
struct Ev; struct T; struct Op;
struct Md { virtual void v0(); virtual void v1(); virtual void v2(Ev*); u32 z[34]; u32 n; };
struct Op { u32 z[2]; s64 dl; s8 pr; u8 z1[31]; u32 fl; u32 z2[3]; int ty; u32 z3[15]; s64 a128; };
struct Ev { u32 z[9]; int* ty; u32 z1[2]; void* x; int* q; u32 z2[2]; } __attribute__((aligned(16)));
struct T { u8 z[328]; Md* md; u8 z1[160]; s64* w; };
static inline bool isf(const int* p) { return (u32)(*p - 10) <= 1 || *p == 6 || *p == 7 || *p == 17; }
static inline bool isw(int p) { switch (p) { case 10: case 11: case 6: case 7: case 17: return true; } return false; }
static inline bool g1(const s64& a, const s64& b) { return a > b; }
static inline bool g2(s64 a, s64 b) { if (a > b) return true; return false; }
static inline int g3(s64 a, s64 b) { return a > b ? 1 : 0; }
static inline int g4(s64 a, s64 b) { if (a > b) return 1; return 0; }
static inline bool g5(s64 a, s64 b) { bool r = true; if (a <= b) r = false; return r; }
static inline int g6(s64 a, s64 b) { int r = 1; if (a <= b) r = 0; return r; }
static inline bool g7(const s64* a, const s64* b) { return *b < *a; }
static inline bool g8(const Op* o, s64 t) { return t > o->dl; }
static inline bool g9(const Op* o, s64 t) { return o->dl != 0 && t > o->dl; }
struct Op_tw : Op {};
bool f(T* t, Op* o, s8* pri, int* cnt, s64* tm, void* x) { Op_tw* o_q = (Op_tw*)o; if (unlikely((o->fl & 0x200) != 0)) return false; if (unlikely(o->a128 == 0) && isf(&o->ty)) return false; u32 n = t->md->n; Ev e = {0}; e.ty = &o->ty; e.x = x; e.q = (int*)__builtin_alloca(n * 4); fn_00bc80a0(e.q, 0, n * 4); t->md->v2(&e); for (u32 i = 0; i < n; i++) *tm = *tm + t->w[i] * e.q[i]; u8 l; if (pri && cnt && (l = g3(*tm, o->dl), unlikely(l))) { if (o->pr > *pri) { *pri = o->pr; *cnt = 1; } else if (o->pr == *pri) ++*cnt; return true; } return false; }
