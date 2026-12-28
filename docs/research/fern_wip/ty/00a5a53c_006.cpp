// flags: -O2
#include "wkc2.h"
struct Pp { int a, b; }; struct Vt { int z[3]; void (*m_12)(void*, Pp); u32 (*m_16)(void*, Pp); }; extern "C" { extern const Vt g_01354784_; }
void* g_015349d0_[2] = {(void*)1};
static int __attribute__((noinline)) stub_00a5a344(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a5a0d8(int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline u32 cl(Pp p) { return g_01354784_.m_16(g_015349d0_[0], p); }
int f(int, const Pp* p) { u8 h66275_ = (u32)p; Pp v; v.a = ((const Pp*)h66275_)->a; v.b = ((const Pp*)h66275_)->b; int r = stub_00a5a344(1); if (r) return r; for (;;) { if (!cl(v)) return r; r = stub_00a5a0d8(1); if (r) return r; } }
// as ._Z1fiPK2Pp 00a5a53c
