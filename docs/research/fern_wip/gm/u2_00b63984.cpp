#include "wkc2.h"
struct Tm { char z[16]; u32 m_16; char y[20]; u32 m_40; u32 m_44; };
static inline char* el(const Tm* t, u32 i) { return (char*)t + i + t->m_16; }
u32 f(Tm* t, int id) { int* p = (int*)el(t, t->m_44); u32 i = 0; for (; i < t->m_40; i++) if (p[i] == id) break; return i; }
// as ._Z1fP2Tmi 00b63984
