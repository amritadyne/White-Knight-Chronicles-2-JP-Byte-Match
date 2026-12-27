#include "wkc2.h"
struct Tb { const char* m_0; u32 m_4, m_8; }; extern "C" { int fn_00bc97a0(const char*, const char*); }
extern "C" { Tb g_01432794_[4] = { {"a", 1, 2} }; }
void f(const char* n, u32* a, u32* b) { Tb* t = g_01432794_; for (; t->m_0; t++) if (fn_00bc97a0(t->m_0, n) == 0) break; u32 y = t->m_8; u32 x = t->m_4; *b = y; *a = x; }
// as ._Z1fPKcPjS1_ 00b5db50
