#include "wkc2.h"
struct Gc_00a4d6a4 { char z[140]; int m_140, m_144, m_148; int m_152[5]; int m_172; }; Gc_00a4d6a4 g_015348e4_; extern "C" { u32 fn_00a40d28(void*); u32 fn_00a525c8(); void* fn_00a52554(u32); }
u32 f_00a4d6a4(u32 n) { Gc_00a4d6a4* g = &g_015348e4_; u32 r = 0; if (!g->m_172) { r = fn_00a40d28(g->m_152); if (r) return r; g->m_148 = 1; g->m_140 = 0; g->m_144 = 0; r = (u32)fn_00a52554(n); int q = fn_00a525c8(); if (q) r = q; } g->m_172++; return r; }
// as ._Z10f_00a4d6a4j 00a4d6a4
