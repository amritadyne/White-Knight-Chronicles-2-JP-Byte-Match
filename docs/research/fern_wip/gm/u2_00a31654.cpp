#include "wkc2.h"
struct T4 { int a[10]; }; struct Ss { char z[1092]; int m_1092; char y[36]; T4 m_1132; };
u32 f(const Ss* s, T4* o) { if (!s || !o) return 3; if (s->m_1092 == 2) return 5; __builtin_memcpy(o, &s->m_1132, 40); return 0; }
// as ._Z1fPK2SsP2T4 00a31654
