#include "wkc2.h"
extern "C" { void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); void fn_00a92520(); void fn_00a91634(); }
extern u32 g_0141b690_[1], g_01431570_[1];
struct Bm { char z0[12]; u32 m_12; short m_16, m_18; char m_20, m_21; signed char m_22; char m_23; int m_24; int m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60, m_64, m_68; void (*m_72)(int, int); int m_76, m_80, m_84; };
struct Gg { u32 z[2]; u32 m_8; u32 y[6]; Bm* m_36; int m_40; }; extern Gg g_01534a84_;
static Bm* __attribute__((noinline)) stub_00a799c0(int, const char*) { Bm* r; __asm__ volatile ("" : "=r"(r)); return r; }
static int __attribute__((noinline)) stub_00a79c40(int) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static void __attribute__((noinline)) stub_00a7a138(Bm*) { __asm__ volatile ("" : : : "memory"); }
#define MN(a,b) ((a)<(b)?(a):(b))
#define MX(a,b) ((a)>(b)?(a):(b))
extern "C" void* fn_00bc8580(void*, const void*, u32);
static int __attribute__((noinline)) stub_00a79d60(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static char* __attribute__((noinline)) stub_00a79da0(int, int) { char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a79b54(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static char* __attribute__((noinline)) stub_00a79e60(int) { char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a79bdc(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static char* __attribute__((noinline)) stub_00a79ea0(int) { char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a79cf8(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a7a2f0(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a7a434(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline u32 g(int id, const char* d, int n) { int r = 0; Bm* p = stub_00a799c0(id, "Write"); if (p) { while (r < n) {  int k = MN(n - r, stub_00a79cf8(id)); if (k <= 0) break; fn_00bc8580(stub_00a79ea0(id), d + r, k); r += k; stub_00a7a434(id, k); p->m_21 = 1; } } return r; }
u64 f(int id, const char* d, int n) { return g(id, d, n); }
// as ._Z1fiPKci 00a7a824
