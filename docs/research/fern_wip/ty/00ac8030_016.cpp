// flags: -O2
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { unsigned long long h__ = (u32)p; u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(((u32*)(u32)h__), n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
struct Md { char z[56]; Md* m_56; }; struct Gg { volatile u32 m_0; char z[36]; Md* m_40; }; extern "C" { extern Gg g_0153d208_; void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adf308(void*, const char*); void fn_00adfefc(void*); void fn_00ab6ca0(void*, u32, u32); void* fn_00ab6da8(u32, u32, u32); }
struct Mx { char z[40]; Mx(const char* n) { fn_00adf308(this, n); } ~Mx() { fn_00adfefc(this); } static void* operator new(__SIZE_TYPE__ n) { return fn_00ab6da8(n, 0x10420000, 3); } static void operator delete(void* p) { fn_00ab6ca0(p, 0x10420000, 3); } };
void f() { if (ld(&g_0153d208_.m_0)) return; Mx* m = (Mx*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock"); if (cas(&g_0153d208_.m_0, 0, (u32)m)) return; delete m; }
// as ._Z1fv 00ac8030
