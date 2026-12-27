#include "wkc2.h"
struct Gc { char z[140]; int m_140, m_144, m_148; int m_152[5]; int m_172; }; extern Gc g_015348e4_; extern "C" { u32 fn_00a40d28(void*); void* fn_00a52554(u32); u32 fn_00a525c8(); }
u32 f(u32 n) { u32 r = 0; Gc* g = &g_015348e4_; if (!g->m_172) { r = fn_00a40d28(g->m_152); if (r) return r; g->m_148 = 1; g->m_144 = 0; g->m_140 = 0; r = (u32)fn_00a52554(n); u32 q = fn_00a525c8(); if (q) r = q; } g->m_172++; return r; }
// as ._Z1fj 00a4d6a4
