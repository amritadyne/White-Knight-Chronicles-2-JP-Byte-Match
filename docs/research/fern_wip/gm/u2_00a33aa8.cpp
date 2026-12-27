#include "wkc2.h"
struct Cf { int m_0, m_4, m_8; char z[152]; int m_164, a, m_172, b, m_180, c, m_188, d, m_196, m_200; char y[24]; char m_228[120]; int m_348, m_352, m_356, m_360, m_364, m_368, m_372; }; struct Gv { char z[216]; int m_216; }; extern "C" { extern Gv* g_01531668_; }
extern "C" { void* memset(void*, int, unsigned int); void* memcpy(void*, const void*, unsigned int); }
static u32 __attribute__((noinline)) stub_00a406b4() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a2a130(void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Cf* c) { if (!c) return 3; memset(c, 0, 376); c->m_4 = 256; c->m_8 = 0; if (g_01531668_) c->m_348 = g_01531668_->m_216 + 1; else c->m_348 = stub_00a406b4() % 1000 + 6000; c->m_164 = 0; c->m_172 = 0; c->m_180 = 0; c->m_188 = 0; c->m_196 = 0; c->m_200 = 0; c->m_352 = 0; c->m_356 = 0; c->m_360 = 0; c->m_364 = 1; c->m_368 = 8192; c->m_372 = 8192; stub_00a2a130(c->m_228); c->m_0 = 1; return 0; }
// as ._Z1fP2Cf 00a33aa8
