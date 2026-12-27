#include "wkc2.h"
typedef long long s64; typedef unsigned long long u64; struct Tt { char z0[48]; s64 m_48[2122]; int m_17024; char z17028[2068]; int m_19096; char z19100[1124]; u32 m_20224; union { int m_20228; struct { unsigned short q, m_20230; } h; }; };
void f(Tt* s) { s->m_48[s->m_17024 * 16 + 82] = s->h.m_20230 | 0x30000; s->m_20224 += (s->m_20228 + 3) & ~3; int i = s->m_17024; if (i > 0 && s->m_48[i * 16 + 64] >= 0) { s->m_19096 += 3; } else { s->m_19096 += 2; } s->m_17024 = i + 1; }
// as ._Z1fP2Tt 00a90180
