#include "wkc2.h"
typedef long long s64;
struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };
static inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
static inline void ini(Nd* s) { s->m_0 = s; s->m_4 = s; s->m_8 = -1; s->m_12 = 0; }
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Sq : Nd { void* m_16; Nd m_20; int m_36, m_40, m_44; }; struct Tk : Nd { char z16[8]; short m_24, m_26, m_28; char z30[34]; int m_64, m_68, m_72, m_76; char z80[5]; u8 m_85; }; struct Gq { int z0; Nd m_4; Nd m_20; Sq* m_36; int m_40; Nd m_44; int z60, z64, m_68; };  struct Pq { char z[96]; }; struct Pt : Nd { int m_16, m_20; Nd m_24; Nd m_40; Pq m_56; char y[8]; int m_160, m_164; s64 m_168; float m_176, m_180, m_184; }; struct Gp { int z0; Nd m_4; Nd m_20; char z36[56]; Pq m_92; }; Gp g_01534c14_; extern "C" void* memcpy(void*, const void*, unsigned long);
static inline void unl(Nd* s) { Nd* p = s->m_0; if (s != p) { p->m_4 = s->m_4; s->m_4->m_0 = p; s->m_4 = s; s->m_0 = s; } }
static inline void ins(Nd* s, Nd* n) { Nd* x = n->m_0; s->m_4 = n; s->m_0 = x; x->m_4 = s; s->m_4->m_0 = s; }
extern "C" void* fn_00bc8580(void*, const void*, u32);
int f(int k, int x) {  Nd* s0 = g_01534c14_.m_20.m_4; Pt* s; if (s0->m_8 >= 0) s = (Pt*)s0; else s = 0; if (!s) { if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxport.c", 608, "empty port slot\n"); return -1; } ini(&s->m_24); ini(&s->m_40); s->m_12 = 1; s->m_16 = x; s->m_20 = k; if (k == 1) fn_00bc8580(&s->m_56, &g_01534c14_.m_92, 96); s->m_160 = 0; s->m_164 = -1; s->m_168 = 0; s->m_176 = 0; s->m_180 = 0; s->m_184 = 0; unl(s); ins(s, &g_01534c14_.m_4); return s->m_8;  }
// as ._Z1fii 00a86f7c
