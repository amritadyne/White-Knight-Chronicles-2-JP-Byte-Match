#include "wkc2.h"
typedef long long s64; union Du { u64 u; struct { u32 a, b; } s; }; struct Jq { char h[48]; Du fl[2122]; int m_17024; int y; Du cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228, m_20232, m_20236; } __attribute__((aligned(128)));
extern "C" { void fn_01059308(Jq*); void fn_01059408(Jq*); }
void f(Jq* q) { if (q && q->m_20232) { fn_01059308(q); fn_01059408(q); q->m_20232 = 0; } }
// as ._Z1fP2Jq 00a9152c
