#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
struct Md { char z[56]; Md* m_56; }; struct Gg { volatile u32 m_0; char z[36]; Md* m_40; }; extern "C" { extern Gg g_0153d208_; void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adf308(void*, const char*); void fn_00adfefc(void*); void fn_00ab6ca0(void*, u32, u32); void* fn_00ab6da8(u32, u32, u32); }
static void __attribute__((noinline)) stub_00ac8030() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00ac7fc0(Md*, u32*, const char***) { __asm__ volatile ("" : : : "memory"); }
extern "C" int fn_00ac7e60(const char*, const char*);
Md* f(const char* s) { Md* r = 0; if (s) { stub_00ac8030(); void* l = (void*)ld(&g_0153d208_.m_0); fn_00adfe40(l); for (Md* m = g_0153d208_.m_40; m && !r; m = m->m_56) { u32 n; const char** v; v = 0; n = 0; stub_00ac7fc0(m, &n, &v); for (u32 i = 0; i < n; i++) { if (v[i] && !fn_00ac7e60(v[i], s)) { r = m; break; } } } fn_00adfd88(l); } return r; }
// as ._Z1fPKc 00ac8bac
