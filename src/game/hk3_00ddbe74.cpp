#include "wkc2.h"
struct E_00ddbe74 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* v6(void*); };
struct O0_00ddbe74 { virtual void q(); u32 z[3]; }; struct O_00ddbe74 : O0_00ddbe74, E_00ddbe74 { }; struct T_00ddbe74 { u32 z[8]; O_00ddbe74* m_32; void** m_36; void* g(int i) { return m_32->v6(m_36[i]); } }; void* f_00ddbe74(T_00ddbe74* t, int i) { return (void*)t->m_32->v6(t->m_36[i]); }
// as ._Z10f_00ddbe74P10T_00ddbe74i 00ddbe74
