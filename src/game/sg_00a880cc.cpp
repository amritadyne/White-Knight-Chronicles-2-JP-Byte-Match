#include "wkc2.h"
extern "C" { extern const float g_011bd1b0_[4][128]; extern const float g_011bd9b0_[16]; extern const float g_011bd9f0_[16]; } const float g_011bd1b0_[4][128] = {{1}}; const float g_011bd9b0_[16] = {1}; const float g_011bd9f0_[16] = {1};
struct Ev_00a880cc { int m_0; s16 m_4, m_6; };
static inline int al(float t) { return ((int)t + 7) & ~7; }
int f_00a880cc(Ev_00a880cc* e, int a1_, int a2_) { int n = 0; if ((a1_ | a2_) & 0xffff) { u16 a1 = a1_, a2 = a2_; u32 am = a1 >> 15; float t = g_011bd1b0_[(am ^ 1) * 2][(a1 >> 8) & 127]; if (e) { e->m_0 = al(t * 48000.0f); e->m_4 = 4096; e->m_6 = am; e++; } n++; float d = g_011bd9b0_[(a1 >> 4) & 15]; float s = g_011bd9f0_[a1 & 15]; if (d != 0.0f && s != 1.0f) { if (e) { e->m_0 = al(d * 48000.0f); e->m_4 = (int)(s * 4096.0f); e->m_6 = 4; e++; } n++; } u32 md = a2 >> 13; float v = g_011bd1b0_[md >> 1][(a2 >> 6) & 127]; if (v != 0.0f) { if (e) { if (md == 2 || md == 6) { e->m_0 = al(v * (s * 48000.0f)); e->m_4 = 0; } else { e->m_0 = al(v * ((1.0f - s) * 48000.0f)); e->m_4 = 4096; } if (md == 4) e->m_6 = 1; else if (md == 6) e->m_6 = 4; else e->m_6 = 0; } n++; } } return n; }
// as ._Z10f_00a880ccP11Ev_00a880ccii 00a880cc
