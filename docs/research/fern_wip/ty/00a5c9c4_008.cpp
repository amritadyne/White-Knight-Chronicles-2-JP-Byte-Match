// flags: -O3 -fno-strict-aliasing -fno-exceptions
// flags: -O2
#include "wkc2.h"
union K8 { u64 v; u32 w[2]; }; struct Pr { u32 a; u32 b; }; static inline u64 mk(Pr p) { return ((u64)p.a << 32) | p.b; }
struct Kz { u64 v; }; struct Vt { int z[3]; void (*m_12)(void*, K8); void* (*m_16)(void*, u64); K8 (*m_20)(void*, void*); }; extern "C" { extern Vt g_01354784_; }
struct Gq { int z[3]; void* m_12; }; struct Vv { int z[26]; Pr m_104; }; extern "C" { extern Gq g_01534a64_; }
static void __attribute__((noinline)) stub_00a5c778(void*) { __asm__ volatile ("" : : : "memory"); }
void f(Vv* v) { void* t = g_01354784_.m_16(g_01534a64_.m_12, mk(v->m_104)); if (t) { stub_00a5c778(t); K8 o = g_01354784_.m_20(g_01534a64_.m_12, t); g_01354784_.m_12(g_01534a64_.m_12, o); } v->m_104.b = 0; v->m_104.a = 0; }
// as ._Z1fP2Vv 00a5c9c4
