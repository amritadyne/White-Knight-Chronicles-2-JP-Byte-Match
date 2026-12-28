// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Rf { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); u32 z; int m_8; void ad() { m_8++; } void rl() { if (--m_8 == 0) v5(); } }; extern __thread Rf* tls_00c8e940; static inline Rf*& gt() { return tls_00c8e940; } struct Tp { u32 a; Rf* p; }; struct Sp { Rf* m_p; void set(Rf* p) { if (p) p->ad(); if (m_p) m_p->rl(); m_p = p; } }; extern __thread Sp sp_00c8e940;
void f_00c8e940(Rf* p) { if (p) p->ad(); if (tls_00c8e940) tls_00c8e940->rl(); tls_00c8e940 = p; }
