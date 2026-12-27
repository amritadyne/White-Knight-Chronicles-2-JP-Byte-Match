#include "wkc2.h"
struct P6 { char z[40]; u8 m_40; }; extern "C" void fn_00ae99c8(P6*);
void f(P6* p, int v) { if (p->m_40 != v) { fn_00ae99c8(p); p->m_40 = v; } }
// as ._Z1fP2P6i 00b6a984
