#include "wkc2.h"
typedef long long s64; union Du_00a90180 { u64 u[16]; u32 a[32]; }; struct Jq_00a90180 { char h[48]; Du_00a90180 fl[132]; u64 g[10]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228; } __attribute__((aligned(128)));
void f_00a90180(Jq_00a90180* q) { q->fl[q->m_17024 + 5].u[2] = (u16)q->m_20228 | 0x30000; q->m_20224 += (q->m_20228 + 3) & ~3; if (q->m_17024 > 0 && (int)q->fl[q->m_17024 + 4].u[0] >= 0) q->m_19096 += 3; else q->m_19096 += 2; q->m_17024++; }
// as ._Z10f_00a90180P11Jq_00a90180 00a90180
