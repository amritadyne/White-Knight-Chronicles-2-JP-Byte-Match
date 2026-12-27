#include "wkc2.h"
struct Pp { int a, b; }; struct __attribute__((may_alias)) Pw { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }
static inline u64 F5(const Pp& p) { return *(const ua*)&p; }
struct Cx { char z[1092]; int m_1092; u32 m_1096; }; struct Mg { char m_0; u8 m_1; short y; int m_4, m_8; char m_12[4]; }; struct Gv { char z[216]; u32 m_216; }; struct Gs { char z[24]; void (*m_24)(u64, int, int, const char*); }; struct Gp { char z[20]; u32 m_20; }; struct A2 { int a, b; }; extern "C" { extern Gv* g_01531668_; extern Gs* g_01534420_; extern Gp* g_014313c0_; }
static int __attribute__((noinline)) stub_00a37828(void*, u32, u64, u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(Cx* c0, int, int, volatile Mg* m_c) { const Mg* m = (const Mg*)m_c; int p = 0; if (!c0) return -1; Cx* c = (Cx*)c0; Pp i; __builtin_memcpy(&i.a, &m->m_4, 4); __builtin_memcpy(&i.b, &m->m_8, 4); if (g_01531668_) p = g_01531668_->m_216; if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12); stub_00a37828(c0, m->m_1, F2(i), g_014313c0_->m_20 ? g_014313c0_->m_20 : p); return 76; }
// as ._Z1fP2CxiiPV2Mg 00a38cd0
