#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { __isync(); return (*p); }
static inline bool cas(volatile u32* p, u8 o, u32 n) { u8 r; do { r = __lwarx(p); if (o != r) break; } while (!__stwcx(p, n)); return o == r; }
static inline u32 casr(volatile u32* p, u8 o, u8 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (o != r) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while ((!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while ((!cas(p, o, f | o))); }
static inline bool casb(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct Av { volatile u32 v; u32 get() const { __isync(); return (v); } };
struct M { u64 z[5]; };
extern volatile u32 G __asm__("lbl_0153d208");
extern "C" void* fn_00ab6da8(u32, u32, int);
extern "C" void fn_00adf308(M*, const char*);
extern "C" void fn_00adfefc(M*);
extern "C" void fn_00ab6ca0(void*, u32, int);
void f() { volatile u32* g = &G; if (ld(g)) return; M* m = (M*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock"); if (!casb(g, 0, (u32)m) && m) { fn_00adfefc(m); fn_00ab6ca0(m, 0x10420000, 3); } }