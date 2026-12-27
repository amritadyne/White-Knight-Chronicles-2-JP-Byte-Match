#include "wkc2.h"
struct T4_00a31654 { int a[10]; }; struct Ss_00a31654 { char z[1092]; int m_1092; char y[36]; T4_00a31654 m_1132; };
u32 f_00a31654(const Ss_00a31654* s, T4_00a31654* o) { if (!s || !o) return 3; if (s->m_1092 == 2) return 5; __builtin_memcpy(o, &s->m_1132, 40); return 0; }
// as ._Z10f_00a31654PK11Ss_00a31654P11T4_00a31654 00a31654
