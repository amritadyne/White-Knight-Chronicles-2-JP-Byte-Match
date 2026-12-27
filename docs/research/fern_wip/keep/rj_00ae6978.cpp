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

extern "C" { void* fn_00bc96b0(void*, const void*, u32); void fn_00bcde40(const void*); bool fn_00bcde30(void*, u32, bool); } typedef u32 sz_; struct Sv { void* al; }; struct St : Sv { union { char bf[16]; char* pt; }; sz_ n; sz_ rs;
 char* mp() { return 16 <= rs ? pt : bf; } const char* mp() const { return 16 <= rs ? pt : bf; } void eos(sz_ k) { mp()[n = k] = 0; } bool ins(const char* p) { if (p < mp() || mp() + n <= p) return false; return true; } void xran() const; bool grow(sz_ k, bool t = false);
 St& erase(sz_ o, sz_ c = (sz_)-1) { if (n < o) xr(); if (n - o < c) c = n - o; if (0 < c) { fn_00bc96b0(mp() + o, mp() + o + c, n - o - c); sz_ k = n - c; eos(k); } return *this; }
 void xr() const { fn_00bcde40(this); }
 St& asg(const St& r, sz_ o, sz_ c) { if (r.n < o) xr(); sz_ k = r.n - o; if (c < k) k = c; if (this == &r) { erase((sz_)(o + k)); erase(0, o); } else if (gr(k)) { cpy(mp(), r.mp() + o, k); eos(k); } return *this; }
 bool gr(sz_ k) { return fn_00bcde30(this, k, false); } static void cpy(char* a, const char* b, sz_ k) { __builtin_memcpy(a, b, k); }
 St& asg(const char* p, sz_ k) { if (ins(p)) return asg(*this, p - mp(), k); if (gr(k)) { cpy(mp(), p, k); eos(k); } return *this; } St& asg(const char* p) { return asg(p, __builtin_strlen(p)); } };
extern "C" int fn_01057a08(int); struct GG { u32 z; St s; }; extern GG gg __asm__("lbl_015502c8");

void f() { gg.s.asg("/app_home/"); fn_01057a08(23); fn_01057a08(14); }
// as ._Z1f 0