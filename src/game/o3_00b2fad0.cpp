#include "wkc2.h"
struct Sb_00b2fad0; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_0105af08(void*, u64); void fn_0105af28(void*); int fn_00b31d50(u32); void fn_00b3227c(void*); int fn_00bcdc80(const char*); }
struct Mx_00b2fad0 { u64 x[3]; void lk() { fn_0105af08(x, 0); } void ul() { fn_0105af28(x); } };
extern u32 rw_; extern Mx_00b2fad0 g_m;
struct Sb_00b2fad0 { u32 z[3]; u32 m_12; int m_16; u32 y[6]; u32 m_44; u32 w[3]; void ck() { if (fn_00b31d50(m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } } int dc() { fn_0105b108(&rw_); int n = --m_16; fn_0105b068(&rw_); return n; } void rel() { fn_0105b108(&rw_); int n = --m_16; fn_0105b068(&rw_); if (n == 0) { g_m.lk(); ck(); fn_00b3227c(this); g_m.ul(); } } void ad() { fn_0105b108(&rw_); m_16++; fn_0105b068(&rw_); } };
extern Sb_00b2fad0 g_b[31];
extern "C" Sb_00b2fad0* stub_q0_00b2fad0(u32 i) { rw_ = 0; return g_b + i; }
u32 rw_; Sb_00b2fad0 g_b[31]; Mx_00b2fad0 g_m;
struct Rf_00b2fad0 { Sb_00b2fad0* p; Rf_00b2fad0() : p(0) {} ~Rf_00b2fad0() { if (p) { p->rel(); p = 0; } } void set(Sb_00b2fad0* q) { p = q; if (q) q->ad(); } u32 sz() const volatile { return p->m_12; } void ass(volatile Rf_00b2fad0& o) { if ((void*)this != (void*)&o) { if (p) { p->rel(); p = 0; } Sb_00b2fad0* q = o.p; p = q; if (q) q->ad(); } } };
struct Rg_00b2fad0 { u32 cur; volatile u32 beg; u32 end; };
struct Bs_00b2fad0 { Rg_00b2fad0 g; mutable u32 m_12; Rf_00b2fad0 r; u32 gb() const { return g.beg; } void sm(u32 v) { m_12 = v; } void up() const { m_12 = g.beg; } void s1(u32 b, u32 e) { g.beg = b; g.end = e; g.cur = b; } void st( Rf_00b2fad0& s, u32 off, u32 n); Bs_00b2fad0( Rf_00b2fad0& s, u32 off, u32 n); };
inline void Bs_00b2fad0::st( Rf_00b2fad0& s, u32 off, u32 n) { Sb_00b2fad0* sp = s.p; u32 z = sp->m_12; if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { __asm__ volatile ("tw 31,1,1"); return; } r.ass(s); g.beg = off; g.cur = off; g.end = e; up(); } }
Bs_00b2fad0::Bs_00b2fad0( Rf_00b2fad0& s, u32 off, u32 n) { st(s, off, n); }
// as ._ZN11Bs_00b2fad0C1ER11Rf_00b2fad0jj 00b2fad0
