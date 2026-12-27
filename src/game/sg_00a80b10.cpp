#include "wkc2.h"
typedef long long s64;
struct Nd_00a80b10 { Nd_00a80b10* m_0; Nd_00a80b10* m_4; int m_8; };
static inline Nd_00a80b10* nx(Nd_00a80b10* s) { Nd_00a80b10* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
template<class T_00a80b10> static inline T_00a80b10* nxt(Nd_00a80b10* s) { Nd_00a80b10* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a80b10*)n; }
struct Vt_00a80b10 { void* m_0; void* m_4; void (*m_8)(int); void (*m_12)(int); void (*m_16)(int, int); int (*m_20)(int, int); void (*m_24)(int, void*, int); int (*m_28)(int); void* (*m_32)(int); void (*m_36)(int, int); };
struct Fs_00a80b10 : Nd_00a80b10 { int m_12; u8 m_16, m_17; int m_20, m_24; Vt_00a80b10* m_28; }; struct Fb_00a80b10 { Fb_00a80b10* m_0; int m_4, m_8; short m_12, m_14; }; struct Bs_00a80b10 : Nd_00a80b10 { int m_12; u32 m_16; int m_20, m_24, m_28; Fb_00a80b10* m_32; }; struct Gd_00a80b10 { int z[3]; int m_12; Fb_00a80b10* m_16; Bs_00a80b10* m_20; int z24; Nd_00a80b10 m_28; int z40; Nd_00a80b10 m_44; int z56; Fs_00a80b10* m_60; int m_64; Nd_00a80b10 m_68; int z80; Nd_00a80b10 m_84; }; Gd_00a80b10 g_01534b84_; extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" { void fn_00a7a920(int); int fn_00aa5d44(u32, const char*, int, const char*, ...); }
static inline Fs_00a80b10* fs(int h, const char* n) { if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs_00a80b10* s = &g_01534b84_.m_60[h]; if (s->m_16) return s; } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 201, "'sgxFileStr%s' unknown file stream ID (%d)\n", n, h); return 0; }
extern "C" { static int __attribute__((noinline)) stub_00a80090(Fs_00a80b10*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a8023c(Fs_00a80b10*) { __asm__ volatile ("" : : : "memory"); } }
static inline void unl(Nd_00a80b10* s) { Nd_00a80b10* p = s->m_0; if (s != p) { p->m_4 = s->m_4; s->m_4->m_0 = p; s->m_4 = s; s->m_0 = s; } }
static inline void ins(Nd_00a80b10* s, Nd_00a80b10* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
int f_00a80b10(void* p, s64 a, s64 b) { Bs_00a80b10* s = (Bs_00a80b10*)nx(&g_01534b84_.m_44); if (!s) { if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 400, "empty memory stream slot (%X, %d, %d)\n", p, a, b); return -1; } s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; s->m_28 = 0; s->m_32 = 0; unl(s); ins(s, &g_01534b84_.m_28); return s->m_8; }
// as ._Z10f_00a80b10Pvxx 00a80b10
