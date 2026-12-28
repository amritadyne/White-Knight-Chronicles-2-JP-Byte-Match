#include "wkc2.h"
extern "C" { void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); void fn_00a92520(); void fn_00a91634(); }
extern u32 g_0141b690_[1], g_01431570_[1];
struct Bm_00a7a434 { char z0[12]; u32 m_12; short m_16, m_18; char m_20, m_21; signed char m_22; char m_23; int m_24; int m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60, m_64, m_68; void (*m_72)(int, int); int m_76, m_80, m_84; };
struct Gg_00a7a434 { u32 z[2]; u32 m_8; u32 y[6]; Bm_00a7a434* m_36; int m_40; }; extern Gg_00a7a434 g_01534a84_;
extern "C" { static Bm_00a7a434* __attribute__((noinline)) stub_00a799c0(int, const char*) { Bm_00a7a434* r; __asm__ volatile ("" : "=r"(r)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a79c40(int) { int r; __asm__ volatile ("" : "=r"(r)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a7a138(Bm_00a7a434*) { __asm__ volatile ("" : : : "memory"); } }
#define MN(a,b) ((a)<(b)?(a):(b))
#define MX(a,b) ((a)>(b)?(a):(b))
extern "C" void* fn_00bc8580(void*, const void*, u32);
extern "C" { static int __attribute__((noinline)) stub_00a79d60(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static char* __attribute__((noinline)) stub_00a79da0(int, int) { char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a79b54(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static char* __attribute__((noinline)) stub_00a79e60(int) { char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a79bdc(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static char* __attribute__((noinline)) stub_00a79ea0(int) { char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a79cf8(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a7a2f0(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a7a434(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00a7a434(int id, int n) { Bm_00a7a434* p = stub_00a799c0(id, "IncBuf"); u32 h__ = (u32)p; if (p == 0) return 0; if ((n < stub_00a79d60(id) ? n : stub_00a79d60(id)) < 0) n = 0; else n = (n < stub_00a79d60(id) ? n : stub_00a79d60(id)); if (n > 0) { fn_00a92520(); int w = p->m_56 + n; while (((Bm_00a7a434*)h__)->m_44 <= w) w -= p->m_44; p->m_56 = w; p->m_64 += n; fn_00a91634(); } return n; }
// as ._Z10f_00a7a434ii 00a7a434
