#include "wkc2.h"
struct P76 { int m_0; int m_4; int m_8; int m_12; int m_16; int m_20; int m_24; int m_28; int m_32; int m_36; int m_40; void* m_44; int m_48; int m_52; int m_56; void* m_60; void* m_64; void* m_68; int m_72; };
struct Ft { int z[29]; int (*m_116)(P76*, u32); int y[24]; int m_216, m_220, m_224; int x[2]; int m_236, m_240; }; struct Hh { char z[164]; int m_164; };
extern "C" { extern int g_01531688_; extern Ft* g_01531668_[]; extern Hh* g_01534420_[]; extern int g_014313c0_[]; int fn_00a2ff70(); int fn_00a2fed8(); int fn_00a34164(); }
static int __attribute__((noinline)) stub_00a2e6f8(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline int g() { if (g_01531688_) return 0; Ft* p = g_01531668_[0]; if (!p) return 0; P76 s; __builtin_memset(&s, 0, sizeof(s)); s.m_0 = p->m_216; s.m_24 = p->m_220; s.m_12 = 8192; s.m_28 = p->m_224; s.m_4 = 256; s.m_16 = 8192; s.m_8 = 1402; s.m_52 = 65535; s.m_20 = 30; s.m_56 = 0; s.m_36 = p->m_236; s.m_44 = g_01534420_[0] ? &g_01534420_[0]->m_164 : 0; s.m_32 = p->m_240; s.m_48 = 0; s.m_60 = (void*)fn_00a34164; int r = stub_00a2e6f8(p->m_116(&s, g_014313c0_[0] + 8)); s.m_68 = (void*)fn_00a2ff70; s.m_64 = (void*)fn_00a2fed8; if (r == 0) g_01531688_ = 1; return r; }
int f() { return g(); }
// as ._Z1fv 00a30ed8
