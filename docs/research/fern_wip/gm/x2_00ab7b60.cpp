#include "wkc2.h"
struct Al { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); }; extern Ap g_0141c5d8_;
struct RB { RB(int) __attribute__((noinline)); virtual ~RB(); void nm(const char*) __attribute__((noinline)); char z[212]; u8 m_216; u32 m_220, m_224; char y[44]; }; struct RC : RB { void* m_272; RC(int); virtual ~RC(); }; extern u8 g_0141c61c_; extern "C" void fn_00adea8c(const char*, u32, u32, u32);
RB::RB(int) { __asm__ volatile ("" : : : "memory"); }
__attribute__((noinline)) RB::~RB() { __asm__ volatile ("" : : : "memory"); }
void RB::nm(const char*) { __asm__ volatile ("" : : : "memory"); }
RC::RC(int a) : RB(a) { u32 n = m_224 * m_220; m_272 = g_0141c5d8_.m_8->v0((void*)n, 0x100c010c, 0, 0); if (__builtin_expect(m_272 == 0, 0)) { fn_00adea8c("ramcache(%lux%lu) failed to initialize: couldn't allocate %u bytes\n", m_224, m_220, n); m_216 = 1; } }
// as ._ZN2RCC1Ei 00ab7b60
