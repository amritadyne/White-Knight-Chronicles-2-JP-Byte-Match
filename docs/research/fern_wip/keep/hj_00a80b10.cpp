#include "wkc2.h"
typedef long long s64;
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
static inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Vt { void* m_0; void* m_4; void (*m_8)(int); void (*m_12)(int); void (*m_16)(int, int); int (*m_20)(int, int); void (*m_24)(int, void*, int); int (*m_28)(int); void* (*m_32)(int); void (*m_36)(int, int); };
struct Fs : Nd { int m_12; u8 m_16, m_17; int m_20, m_24; Vt* m_28; }; struct Fb { Fb* m_0; int m_4, m_8; short m_12, m_14; }; struct Bs : Nd { int m_12; u32 m_16; int m_20, m_24, m_28; Fb* m_32; }; struct Gd { int z[3]; int m_12; Fb* m_16; Bs* m_20; int z24; Nd m_28; int z40; Nd m_44; int z56; Fs* m_60; int m_64; Nd m_68; int z80; Nd m_84; }; Gd g_01534b84_; extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" { void fn_00a7a920(int); int fn_00aa5d44(u32, const char*, int, const char*, ...); }
static inline Fs* fs(int h, const char* n) { if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs* s = &g_01534b84_.m_60[h]; if (s->m_16) return s; } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 201, "'sgxFileStr%s' unknown file stream ID (%d)\n", n, h); return 0; }
static int __attribute__((noinline)) stub_00a80090(Fs*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a8023c(Fs*) { __asm__ volatile ("" : : : "memory"); }
static inline void unl(Nd* s) { Nd* p = s->m_0; if (s != p) { p->m_4 = s->m_4; s->m_4->m_0 = p; s->m_4 = s; s->m_0 = s; } }
static inline void ins(Nd* s, Nd* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
int f(void* p, s64 a, s64 b) { Nd* s0 = g_01534b84_.m_44.m_4; Bs* s; if (s0->m_8 >= 0) s = (Bs*)s0; else s = 0; if (!s) { if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 400, "empty memory stream slot (%X, %d, %d)\n", p, a, b); return -1; } s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; s->m_28 = 0; s->m_32 = 0; unl(s); ins(s, &g_01534b84_.m_28); return s->m_8; }
// as ._Z1fPvxx 00a80b10
