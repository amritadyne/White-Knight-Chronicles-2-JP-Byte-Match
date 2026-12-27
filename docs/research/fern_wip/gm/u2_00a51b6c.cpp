#include "wkc2.h"
struct A2 { char m_0[64]; char m_64[28]; char m_92[28]; void* m_120; }; struct Aa { int z[3]; A2* m_12; };
extern "C" { int fn_00a3c7d0(void*); int fn_00a3fc2c(void*); }
void f(Aa* p) { if (p) { fn_00a3c7d0(p->m_12->m_64); fn_00a3c7d0(p->m_12->m_92); fn_00a3fc2c(&p->m_12->m_120); fn_00a3fc2c(&p->m_12); fn_00a3fc2c((void*)((u32)&p & ~15)); } }
// as ._Z1fP2Aa 00a51b6c
