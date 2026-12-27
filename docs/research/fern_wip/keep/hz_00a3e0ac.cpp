#include "wkc2.h"
struct Sa { u64 v; u64 get() const { return v; } operator u64() const { return v; } };static inline u64 rd(const u64& x) { return x; }
static inline u64 rp(const u64* x) { return *x; }
struct Sq { int a, b; };
union Su { u64 v; Sq s; };
struct Fz { int z[2]; u32 (*m_8)(int*, u64, void*, void*, int*); int zz[2]; u32 (*m_20)(int, u64, void*, void*, void*, int*); int y[15]; u32 (*m_84)(u64); }; extern "C" { extern Fz* g_0153165c_; }
struct Ws { int a, b, c, d; }; struct Tm { int m_0, m_4, m_8; Ws m_12; void* m_28; int m_32; };
static Tm* __attribute__((noinline)) stub_00a3e058() { Tm* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a3d000(Ws*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a3de38(Tm*) { __asm__ volatile ("" : : : "memory"); }
u32 f(Tm** h, Sq k, void* a, const Ws* w) { __builtin_memset(h, 0, 4); Tm* t = stub_00a3e058(); u32 r = 3; if (t) { if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12); t->m_28 = a; r = g_0153165c_->m_8(&t->m_8, *(u64*)&k, &t->m_28, &t->m_12, &t->m_32); if (r) stub_00a3de38(t); else { *h = t; t->m_4 = 1; } } return r; }
// as ._Z1fPP2Tm2SqPvPK2Ws 00a3e0ac
