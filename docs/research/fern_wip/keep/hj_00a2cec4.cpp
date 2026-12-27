#include "wkc2.h"
struct Gp { char z[24]; int m_24; char y[4]; char m_28[4216]; }; extern "C" { extern u32 g_015305b8_[]; extern Gp* g_014313c0_; }
extern "C" { void* memset(void*, int, unsigned int); void* memcpy(void*, const void*, unsigned int); }
static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a32a04() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a329c8() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a35344() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a2dc64() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" u32 fn_00a40cb0(void*);
static u32 __attribute__((noinline)) stub_00a40cb0(void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f() { u32 n = g_015305b8_[1]; if (n == 0) return 2; if (n > 1) { g_015305b8_[1] = n - 1; return 0; } u32 r = stub_00a2e6f8(stub_00a32a04()); if (r) return r; int k = stub_00a35344(); u32 e = stub_00a2e6f8(stub_00a329c8()); if (e) return e; if (k == 0) { e = stub_00a2e6f8(stub_00a40cb0(g_014313c0_->m_28)); if (e) return e; g_014313c0_->m_24 = 0; g_015305b8_[1] = 0; g_015305b8_[0] = 0; } stub_00a2dc64(); memset(g_014313c0_, 0, 4244); return k; }
// as ._Z1fv 00a2cec4
