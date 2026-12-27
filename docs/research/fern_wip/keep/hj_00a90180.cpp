#include "wkc2.h"
typedef long long s64; union Wa { s64 d[10]; u64 u[10]; }; struct Jb { char h[48]; Wa w; }; struct Jq { Jb jobs[133]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228; };
void f(Jq* q) { q->jobs[q->m_17024 + 5].w.d[2] = (u16)q->m_20228 | 0x30000; q->m_20224 += (q->m_20228 + 3) & ~3; if (q->m_17024 > 0 && (int)q->jobs[q->m_17024 + 4].w.d[0] >= 0) q->m_19096 += 3; else q->m_19096 += 2; q->m_17024++; }
// as ._Z1fP2Jq 00a90180
