#include "wkc2.h"
struct Bs { void* m_0; int m_4; int z[14]; int m_64, m_68; };
extern "C" u32 fn_00a4f028(void*, Bs*, void*);
u32 f(void* a, void* p, int n, void* e) { Bs s; if (p) { s.m_0 = p; s.m_4 = n; s.m_64 = n; s.m_68 = 1; } else { if (n) return 2; s.m_68 = 0; s.m_64 = 0; } return fn_00a4f028(a, &s, e); }
// as ._Z1fPvS_iS_ 00a4f0d0
