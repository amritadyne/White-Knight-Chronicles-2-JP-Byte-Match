#include "wkc2.h"
struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; struct Gq { int z[3]; u32 m_12; }; struct Pp { union { struct { int a, b; }; u64 v; }; };struct Vt { int z[4]; void* (*m_16)(u32, Pp); void (*m_20)(Pp*, u32); void (*m_24)(Pp*, u32); int (*m_28)(u32, Pp); void (*m_32)(Pp*, u32, Pp); }; extern "C" { extern const Vt g_01354784_; extern Gq g_01534a64_; }
static void __attribute__((noinline)) stub_00a5c778(void*) { __asm__ volatile ("" : : : "memory"); }
void f() { Pp i, n; g_01354784_.m_24(&i, g_01534a64_.m_12); while (!g_01354784_.m_28(g_01534a64_.m_12, i)) { g_01354784_.m_32(&n, g_01534a64_.m_12, i); void* t = g_01354784_.m_16(g_01534a64_.m_12, i); if (t) stub_00a5c778(t); i.a = n.a; i.b = n.b; } }
// as ._Z1fv 00a5c8a8
