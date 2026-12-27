#include "wkc2.h"
union K8 { u64 v; u32 w[2]; }; struct Pr { u32 a, b; }; static inline u64 mk(const volatile Pr& p) { return ((u64)p.a << 32) | p.b; }
typedef u64 __attribute__((aligned(4))) ua; struct __attribute__((packed, aligned(4))) Pj { u64 v; };
struct Kz { u64 v; }; struct Vt { int z[3]; void (*m_12)(void*, K8); void* (*m_16)(void*, u64); K8 (*m_20)(void*, void*); }; extern "C" { extern Vt g_01354784_; }
struct Gq { int z[3]; void* m_12; }; union __attribute__((packed, aligned(4))) Uu { volatile Pr p; u64 v; }; struct Vv { int z[26]; Uu m_104; }; extern "C" { extern Gq g_01534a64_; }
static void __attribute__((noinline)) stub_00a5c778(void*) { __asm__ volatile ("" : : : "memory"); }
void f(const Vv* v_c) { Vv* v = (Vv*)v_c; void* t = g_01354784_.m_16(g_01534a64_.m_12, v->m_104.v); if (t) { stub_00a5c778(t); K8 o = g_01354784_.m_20(g_01534a64_.m_12, t); g_01354784_.m_12(g_01534a64_.m_12, o); } v->m_104.p.a = 0; v->m_104.p.b = 0; }
// as ._Z1fP2Vv 00a5c9c4
