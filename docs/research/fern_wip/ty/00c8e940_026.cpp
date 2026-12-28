// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Rf { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); u32 z; int m_8; void ad() { m_8++; } void rl() { if (--m_8 == 0) v5(); } }; extern __thread Rf* tls_00c8e940;
#define T tls_00c8e940
void f_00c8e940(Rf* p) { if (p) p->ad(); Rf* o = T; if (!o || --o->m_8 != 0) { T = p; return; } o->v5(); T = p; }
