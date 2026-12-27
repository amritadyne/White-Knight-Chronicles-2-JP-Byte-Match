#include "wkc2.h"
struct Nd { u32 z[2]; Nd* m_8; u32 y[2]; void* m_20; };
struct Sm { Nd* p; };
void* f(Nd& q) { Nd* p = &q;void* r = 0; while (p) { r = p->m_20; if (r) break; p = p->m_8; } return r; }
// as ._Z1fR2Nd 00a7b1a8
