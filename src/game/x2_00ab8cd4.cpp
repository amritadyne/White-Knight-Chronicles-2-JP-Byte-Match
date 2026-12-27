#include "wkc2.h"
struct Al_00ab8cd4 { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap_00ab8cd4 { u32 a[2]; Al_00ab8cd4* m_8; u32 m_12; void (*m_16)(void*, void*, u32); }; extern Ap_00ab8cd4 g_0141c5d8_;
struct stub_stub_RB_00ab8cd4 { stub_stub_RB_00ab8cd4(int) __attribute__((noinline)); virtual ~stub_stub_RB_00ab8cd4(); void operator delete(void*) {} void nm(const char*) __attribute__((noinline)); char z[212]; u8 m_216; u32 m_220, m_224; char y[44]; }; extern "C" void fn_00ab6ca0(void*, u32, u32); struct RC_00ab8cd4 : stub_stub_RB_00ab8cd4 { void operator delete(void* p) { fn_00ab6ca0(p, 0x10000100, 3); } void* m_272; RC_00ab8cd4(int); virtual ~RC_00ab8cd4(); }; extern u8 g_0141c61c_; extern "C" void fn_00adea8c(const char*, u32, u32, u32);
stub_stub_RB_00ab8cd4::stub_stub_RB_00ab8cd4(int) { __asm__ volatile ("" : : : "memory"); }
__attribute__((noinline)) stub_stub_RB_00ab8cd4::~stub_stub_RB_00ab8cd4() { __asm__ volatile ("" : : : "memory"); }
void stub_stub_RB_00ab8cd4::nm(const char*) { __asm__ volatile ("" : : : "memory"); }
RC_00ab8cd4::~RC_00ab8cd4() { if (__builtin_expect(m_272 != 0, 1)) g_0141c5d8_.m_8->v4(m_272, 0x100c010c, 0, 0); if (!g_0141c61c_) nm("RAM cache"); }
// as ._ZN11RC_00ab8cd4D0Ev 00ab8cd4
