#include "wkc2.h"
struct Tm_00b63984 { char z[16]; u32 m_16; char y[20]; u32 m_40; u32 m_44; };
static inline char* el(const Tm_00b63984* t, u32 i) { return (char*)t + i + t->m_16; }
u32 f_00b63984(Tm_00b63984* t, int id) { int* p = (int*)el(t, t->m_44); u32 i = 0; for (; i < t->m_40; i++) if (p[i] == id) break; return i; }
// as ._Z10f_00b63984P11Tm_00b63984i 00b63984
