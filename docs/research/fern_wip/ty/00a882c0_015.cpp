// flags: -O2
#include "wkc2.h"
struct Fx { int m_0; u16 a, b; }; struct Tf { char z[2176]; float m_2176[2][32]; }; extern const Tf g_011bd1b0_;
bool f(Fx* o, u32 a, u16 b0) { if (!(a | b0)) return false; u8 b = (u16)b0; float v = g_011bd1b0_.m_2176[(b >> 5) & 1][b & 31]; if (o) { o->b = (b >> 5) & 1; o->a = 0; o->m_0 = ((int)(v * 48000.0f) + 7) & ~7; } return true; }
// as ._Z1fP2Fxjt 00a882c0
