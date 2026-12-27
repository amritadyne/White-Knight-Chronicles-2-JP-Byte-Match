#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
struct Md_00ac8dd8 { char z[56]; Md_00ac8dd8* m_56; }; struct Gg_00ac8dd8 { volatile u32 m_0; char z[36]; Md_00ac8dd8* m_40; int zz; }; extern "C" { void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adf308(void*, const char*); void fn_00adfefc(void*); void fn_00ab6ca0(void*, u32, u32); void* fn_00ab6da8(u32, u32, u32); }
extern "C" { Gg_00ac8dd8 g_0153d208_ = {0}; }
extern "C" { static void __attribute__((noinline)) stub_00ac8030() { __asm__ volatile ("" : : : "memory"); } }
extern "C" int fn_00c5eb48(void*);
void f_00ac8dd8(Md_00ac8dd8* p) { fn_00c5eb48(p); stub_00ac8030(); void* l = (void*)ld(&g_0153d208_.m_0); fn_00adfe40(l); Md_00ac8dd8** q = &g_0153d208_.m_40; while (*q && *q != p) q = &(*q)->m_56; if (*q == p) *q = p->m_56; fn_00adfd88(l); }
// as ._Z10f_00ac8dd8P11Md_00ac8dd8 00ac8dd8
