#define GS_LIB
#include "wkc2_gstring.h"
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
static inline int tc_00bb1ac4(const char* a, const char* b, u32 n) { return n == 0 ? 0 : fn_00b9c258(a, b, n); }
static inline int cr_00bb1ac4(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }
static inline int cs_00bb1ac4(const Ss& s, const Ss& q) { return cr_00bb1ac4(s, 0, s.m_n, q.my(), q.m_n); } static inline int cq_00bb1ac4(const Ss& s, const char* q) { return cr_00bb1ac4(s, 0, s.m_n, q, fn_00b93984(q)); }
struct Li_00bb1ac4_00bb1ac4 { u32 z[6]; Ss m_nm; }; struct Lc_00bb1ac4_00bb1ac4 { Li_00bb1ac4_00bb1ac4* p; Ss name() const { return p->m_nm; } bool eq(const Lc_00bb1ac4_00bb1ac4& o) const; };
bool Lc_00bb1ac4_00bb1ac4::eq(const Lc_00bb1ac4_00bb1ac4& o) const { return p == o.p || (cq_00bb1ac4(name(), "*") != 0 && cs_00bb1ac4(name(), o.name()) == 0); }
// as ._ZNK20Lc_00bb1ac4_00bb1ac42eqERKS_ 00bb1ac4
