#include "wkc2.h"
struct Al_00ab7c1c { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap_00ab7c1c { u32 a[2]; Al_00ab7c1c* m_8; u32 m_12; void (*m_16)(void*, void*, u32); }; extern Ap_00ab7c1c g_0141c5d8_;
struct stub_RB_00ab7c1c { stub_RB_00ab7c1c(int) __attribute__((noinline)); virtual ~stub_RB_00ab7c1c(); void nm(const char*) __attribute__((noinline)); char z[212]; u8 m_216; u32 m_220, m_224; char y[44]; }; struct RC_00ab7c1c : stub_RB_00ab7c1c { void* m_272; RC_00ab7c1c(int); virtual ~RC_00ab7c1c(); }; extern u8 g_0141c61c_; extern "C" void fn_00adea8c(const char*, u32, u32, u32);
stub_RB_00ab7c1c::stub_RB_00ab7c1c(int) { __asm__ volatile ("" : : : "memory"); }
__attribute__((noinline)) stub_RB_00ab7c1c::~stub_RB_00ab7c1c() { __asm__ volatile ("" : : : "memory"); }
void stub_RB_00ab7c1c::nm(const char*) { __asm__ volatile ("" : : : "memory"); }
RC_00ab7c1c::RC_00ab7c1c(int a) : stub_RB_00ab7c1c(a) { u32 n = m_224 * m_220; m_272 = g_0141c5d8_.m_8->v0((void*)n, 0x100c010c, 0, 0); if (__builtin_expect(m_272 == 0, 0)) { fn_00adea8c("ramcache(%lux%lu) failed to initialize: couldn't allocate %lu bytes for RAM cache\n", m_224, m_220, n); m_216 = 1; } }
// as ._ZN11RC_00ab7c1cC2Ei 00ab7c1c
