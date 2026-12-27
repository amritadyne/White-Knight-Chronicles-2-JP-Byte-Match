#include "wkc2.h"
struct Tm { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; u32 m_68; u32 m_72; };
extern "C" int fn_00bc8580(void*, const void*, u32);
void f(Tm* t, void* o, u32 m) { u32 n = t->m_50; if (n > m) n = m; fn_00bc8580(o, (char*)t + t->m_72 + t->m_16, n * 48); }
// as ._Z1fP2TmPvj 00b60c30
