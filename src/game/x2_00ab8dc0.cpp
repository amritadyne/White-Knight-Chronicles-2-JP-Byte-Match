#include "wkc2.h"
struct Al_00ab8dc0 { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap_00ab8dc0 { u32 a[2]; Al_00ab8dc0* m_8; u32 m_12; void (*m_16)(void*, void*, u32); }; extern Ap_00ab8dc0 g_0141c5d8_;
struct stub_RB_00ab8dc0 { stub_RB_00ab8dc0(int) __attribute__((noinline)); virtual ~stub_RB_00ab8dc0(); void nm(const char*) __attribute__((noinline)); char z[212]; u8 m_216; u32 m_220, m_224; char y[44]; }; struct RC_00ab8dc0 : stub_RB_00ab8dc0 { void* m_272; RC_00ab8dc0(int); virtual ~RC_00ab8dc0(); }; extern u8 g_0141c61c_; extern "C" void fn_00adea8c(const char*, u32, u32, u32);
stub_RB_00ab8dc0::stub_RB_00ab8dc0(int) { __asm__ volatile ("" : : : "memory"); }
__attribute__((noinline)) stub_RB_00ab8dc0::~stub_RB_00ab8dc0() { __asm__ volatile ("" : : : "memory"); }
void stub_RB_00ab8dc0::nm(const char*) { __asm__ volatile ("" : : : "memory"); }
RC_00ab8dc0::~RC_00ab8dc0() { if (__builtin_expect(m_272 != 0, 1)) g_0141c5d8_.m_8->v4(m_272, 0x100c010c, 0, 0); if (!g_0141c61c_) nm("RAM cache"); }
// as ._ZN11RC_00ab8dc0D1Ev 00ab8dc0
