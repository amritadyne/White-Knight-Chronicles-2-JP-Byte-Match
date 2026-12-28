// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct E { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* v6(void*); }; struct O { u32 z[4]; E m_16; E* g() { return &m_16; } E& h() { return m_16; } }; struct T { u32 z[8]; O* m_32; void** m_36; }; void* f_00ddbe74(T* t, int i) { E* e = &t->m_32->m_16; return e->v6(t->m_36[i]); }
