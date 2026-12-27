#include "wkc2.h"
struct Nd_00a8023c { Nd_00a8023c* m_0; Nd_00a8023c* m_4; int m_8; };
struct Vt_00a8023c { void* m_0; void* m_4; void (*m_8)(int); void (*m_12)(int); void (*m_16)(int, int); int (*m_20)(int, int); void (*m_24)(int, void*, int); int (*m_28)(int); void* (*m_32)(int); void (*m_36)(int, int); };
struct Fs_00a8023c : Nd_00a8023c { int m_12; u8 m_16, m_17; int m_20, m_24; Vt_00a8023c* m_28; }; struct Fb_00a8023c { Fb_00a8023c* m_0; int m_4, m_8; short m_12, m_14; }; struct Bs_00a8023c : Nd_00a8023c { int m_12; u32 m_16; int m_20, m_24, m_28; Fb_00a8023c* m_32; }; struct Gd_00a8023c { int z[3]; int m_12; Fb_00a8023c* m_16; Bs_00a8023c* m_20; int z24; Nd_00a8023c m_28; int z40; Nd_00a8023c m_44; int z56; Fs_00a8023c* m_60; int m_64; Nd_00a8023c m_68; int z80; Nd_00a8023c m_84; }; Gd_00a8023c g_01534b84_; extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" { void fn_00a7a920(int); int fn_00aa5d44(u32, const char*, int, const char*, ...); }
static inline Fs_00a8023c* fs(int h, const char* n) { if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs_00a8023c* s = &g_01534b84_.m_60[h]; if (s->m_16) return s; } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 201, "'sgxFileStr%s' unknown file stream ID (%d)\n", n, h); return 0; }
extern "C" { static int __attribute__((noinline)) stub_00a80090(Fs_00a8023c*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a8023c(Fs_00a8023c*) { __asm__ volatile ("" : : : "memory"); } }
static inline void unl(Nd_00a8023c* s) { if (s != s->m_0) { s->m_0->m_4 = s->m_4; s->m_4->m_0 = s->m_0; s->m_4 = s; s->m_0 = s; } }
static inline void ins(Nd_00a8023c* s, Nd_00a8023c* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
void f_00a8023c(Fs_00a8023c* s) { if (s->m_28->m_8) s->m_28->m_8(s->m_20); if (s->m_24 >= 0) fn_00a7a920(s->m_24); s->m_20 = -1; unl(s); ins(s, &g_01534b84_.m_84); }
// as ._Z10f_00a8023cP11Fs_00a8023c 00a8023c
