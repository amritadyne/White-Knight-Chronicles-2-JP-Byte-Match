#include "wkc2.h"
struct Nd_00a81310 { Nd_00a81310* m_0; Nd_00a81310* m_4; int m_8; };
template<class T_00a81310> static inline T_00a81310* nxt(Nd_00a81310* s) { Nd_00a81310* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a81310*)n; }
struct Vt_00a81310 { void* m_0; void* m_4; void (*m_8)(int); void (*m_12)(int); void (*m_16)(int, int); int (*m_20)(int, int); void (*m_24)(int, void*, int); int (*m_28)(int); void* (*m_32)(int); void (*m_36)(int, int); };
struct Fs_00a81310 : Nd_00a81310 { int m_12; u8 m_16, m_17; int m_20, m_24; Vt_00a81310* m_28; }; struct Fb_00a81310 { Fb_00a81310* m_0; int m_4, m_8; short m_12, m_14; }; struct Bs_00a81310 : Nd_00a81310 { int m_12; u32 m_16; int m_20, m_24, m_28; Fb_00a81310* m_32; }; struct Gd_00a81310 { int z[3]; int m_12; Fb_00a81310* m_16; Bs_00a81310* m_20; int z24; Nd_00a81310 m_28; int z40; Nd_00a81310 m_44; int z56; Fs_00a81310* m_60; int m_64; Nd_00a81310 m_68; int z80; Nd_00a81310 m_84; }; Gd_00a81310 g_01534b84_; extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" { void fn_00a7a920(int); int fn_00aa5d44(u32, const char*, int, const char*, ...); }
static inline Fs_00a81310* fs(int h, const char* n) { if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs_00a81310* s = &g_01534b84_.m_60[h]; if (s->m_16) return s; } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 201, "'sgxFileStr%s' unknown file stream ID (%d)\n", n, h); return 0; }
extern "C" { static int __attribute__((noinline)) stub_00a80090(Fs_00a81310*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a8023c(Fs_00a81310*) { __asm__ volatile ("" : : : "memory"); } }
int f_00a81310(int h) { Fs_00a81310* s = fs(h, "QueryStatus"); if (s) return stub_00a80090(s, 0, 1); return 0; }
// as ._Z10f_00a81310i 00a81310
