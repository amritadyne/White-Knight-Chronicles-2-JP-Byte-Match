#include "wkc2.h"
static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a32a04() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a329c8() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
struct Gv { char z[68]; int (*m_68)(void*, int); }; extern "C" { extern Gv* g_01531660_; }
u32 f(int* o, void* a, int b) { if (!a) return 3; u32 r = stub_00a2e6f8(stub_00a32a04()); if (r) return r; if (!o) return 3; Gv* g = g_01531660_; u32 k = 0; if (g) { *o = g->m_68(a, b); } else { *o = 0; k = 15; } u32 e = stub_00a2e6f8(stub_00a329c8()); if (e) return e; return k; }
// as ._Z1fPiPvi 00a2af5c
