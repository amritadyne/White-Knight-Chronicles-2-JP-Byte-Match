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
struct M { u64 z[5]; }; struct G_ { M* volatile m; }; typedef M* volatile VP;
VP g __asm__("lbl_0153d208");
extern "C" { void* fn_00ab6da8(u32, u32, int); void fn_00adf308(M*, const char*); void fn_00adfefc(M*); void fn_00ab6ca0(void*, u32, int); }
static inline bool t7(VP* p, M* n) { return cas((volatile u32*)p, 0, (u32)n); }
static inline M* t2(VP* p, M* n) { return (M*)casr((volatile u32*)p, 0, (u32)n); }
static inline M* t3(VP* p, M* n) { return (M*)casi((volatile u32*)p, 0, (u32)n); }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
inline void* operator new(__SIZE_TYPE__ n, u32 t, int k) { return fn_00ab6da8(n, t, k); }
struct MM : M { MM(const char* s) { fn_00adf308(this, s); } ~MM() { fn_00adfefc(this); } };
void f() { if (ld((volatile u32*)&g)) return; M* m = (M*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock"); if (!t7(&g, (M*)m) && m) { fn_00adfefc((M*)m); fn_00ab6ca0(m, 0x10420000, 3); } }