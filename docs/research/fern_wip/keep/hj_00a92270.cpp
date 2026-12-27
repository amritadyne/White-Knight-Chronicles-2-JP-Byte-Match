#include "wkc2.h"
struct Jb { u64 ea; u16 sz; char z[38]; struct { u32 a, b; } w[10]; }; struct Jq { char h[640]; Jb j[128]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x0[96]; u32 b[256]; int m_20224, m_20228, m_20232, m_20236, m_20240, m_20244; } __attribute__((aligned(128)));
extern "C" int fn_00a90180(Jq*);
extern "C" void fn_00a916ac(Jq*);
extern "C" void fn_00a91ba8(Jq*);
extern "C" void fn_00a91cf0(Jq*, int, int, u32, u32, int, int, u32, int);
static inline void add(Jq* q, u32 v) { q->b[q->m_20224 + q->m_20228] = v; q->m_20228++; }
void f(Jq* q, int k, const u32* s, int n) { if (q->m_20224 + q->m_20228 + n > 255) { int ea = q->j[q->m_17024].ea; int sz = q->j[q->m_17024].sz; u32 a4 = q->j[q->m_17024].w[4].b, a5 = q->j[q->m_17024].w[5].b, a6 = q->j[q->m_17024].w[6].b; int x = q->m_20240; int y = q->m_20244; fn_00a90180(q); fn_00a916ac(q); fn_00a91ba8(q); fn_00a91cf0(q, ea, sz, a4, a5, x, y, a6, 0); } add(q, (k << 16) | (n & 0xffff)); for (int i = 0; i < n; i++) add(q, s[i]); }
// as ._Z1fP2JqiPKji 00a92270
