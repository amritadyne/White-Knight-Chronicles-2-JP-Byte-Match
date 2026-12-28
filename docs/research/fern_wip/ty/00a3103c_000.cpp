// flags: -O2
#include "wkc2.h"
struct Cx; struct Q3 { int a, b, c; }; static u32 __attribute__((noinline)) stub_00a2e4f8(int*, Cx*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a2e57c(int*, Cx*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
struct Gw { char z[88]; void (*m_88)(u32, int*); }; extern "C" { extern Gw* g_01531664_; } struct Cx { char z[1080]; u32 m_1080; char y[8]; u32 m_1092; int m_1096; int* m_1100; };
u32 f(Q3* o, Cx* c) { u32 h6723_ = (u32)o; u32 h6551_ = (u32)o; const u32 h6529_ = (u32)o; const int h6406_ = (u32)((Q3*)h6723_); u32 h6241_ = (u32)c; const u32 h5749_ = (u32)((Q3*)h6529_); const u32 h5657_ = (u32)((Cx*)h6241_); u32 h5845_ = (u32)c; const int h5682_ = (u32)o; if (!((Q3*)h6406_)) return 3; ((Q3*)h5682_)->a = 0; o->b = 0; o->c = 0; if (!((Cx*)h5845_)) return 3; const u32 r = stub_00a2e4f8(&((Q3*)h6551_)->a, c); if (r) return r; const u32 e = stub_00a2e57c(&((Q3*)h5749_)->b, c); if (e) return e; if (((Cx*)h5657_)->m_1092 == 2) { const int t = r; g_01531664_->m_88(c->m_1100, &t); o->c = t + o->b; } else o->c = o->b + c->m_1080; return r; }
// as ._Z1fP2Q3P2Cx 00a3103c
