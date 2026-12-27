#include "wkc2.h"
struct Pq { int a; int b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pq& p) { return *(const u64*)&p; }
static inline u64 F5(const Pq& p) { return *(const ua*)&p; }
struct Ob; struct Ar { int m_0; int m_4; int m_8; int m_12; Ob* m_16; }; struct Bk { int m[13]; }; struct Ob { char z[20]; int m_20; Bk m_24; char w[200]; void (*m_276)(Ar*); char w2[12]; Ob* volatile m_292; int m_296; int m_300; int m_304; }; struct Iq { Pq a; int c; int d; int e; void* f; int g[3]; Ob* h; }; struct Vt { int z[4]; Ob* (*m_16)(u32, u64); void (*m_20)(Pq*, u32, Ob*); }; extern "C" { extern const Vt g_01354784_; extern u32 g_015349d0_[]; }
static int __attribute__((noinline)) stub_00a56ef8(Bk*, int, Iq*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline void gj(Pq* o, Ob* b) { Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); o->a = i.a; o->b = i.b; }
static inline void gk(Iq* q, Ob* b) { Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); q->a.a = i.a; q->a.b = i.b; q->c = b->m_300; q->d = b->m_304; q->f = 0; q->h = (Ob*)b->m_292; }
static inline Pq gi(Ob* b) { Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); return i; }
void f(Ar* o) { Ob* b = (Ob*)o->m_16; if (!b) return; Iq q; q.a = gi(b); q.c = b->m_300; q.d = b->m_304; q.f = 0; q.h = (Ob*)b->m_292; if (o->m_4 == 1) { Pq k = { b->m_300, b->m_304 }; Ob* t = g_01354784_.m_16(g_015349d0_[1], F2(k)); if (!t) return; b->m_296 = o->m_0; if (t->m_20 < 0) stub_00a56ef8(&t->m_24, 0, &q); } else b->m_296 = o->m_0; if (b->m_276) { Ar c = *o; c.m_16 = (Ob*)b->m_292; b->m_276(&c); } }
// as ._Z1fP2Ar 00a5b554
