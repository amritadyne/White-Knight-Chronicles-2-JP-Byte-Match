#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, s8 o, s8 n) { u32 r; do { r = __lwarx(p); if (o != r) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u8 o, u32 n) { u8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u8 n) { do { u32 r = __lwarx(p); if (o != r) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, s8 d) { u8 o; do { o = ld(p); } while ((!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while ((!cas(p, o, f | o))); }
static inline bool casb(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct Av { volatile s8 v; u32 get() const { __isync(); return (v); } };
static inline bool cq(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct M;
extern volatile u32 G __asm__("lbl_0153d208");
extern "C" void fn_00adfefc(M*);
extern "C" void fn_00ab6ca0(M*, u32, int);
void f() { M* o; for (;;) { o = (M*)ld(&G); if (!o) return; if (likely(cq(&G, (u32)o, 0))) break; } fn_00adfefc((M*)o); fn_00ab6ca0((M*)o, 0x10420000, 3); }