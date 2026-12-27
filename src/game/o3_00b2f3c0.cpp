#include "wkc2.h"
struct Sb_00b2f3c0; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_0105af08(void*, u64); void fn_0105af28(void*); int fn_00b31d50(u32); void fn_00b3227c(void*); int fn_00bcdc80(const char*); }
struct Mx_00b2f3c0 { u64 x[3]; void lk() { fn_0105af08(x, 0); } void ul() { fn_0105af28(x); } };
extern u32 rw_; extern Mx_00b2f3c0 g_m;
struct Sb_00b2f3c0 { u32 z[3]; u32 m_12; int m_16; u32 y[6]; u32 m_44; u32 w[3]; void ck() { if (fn_00b31d50(m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } } int dc() { fn_0105b108(&rw_); int n = --m_16; fn_0105b068(&rw_); return n; } void kk() { fn_00b3227c(this); } void k2() const { fn_00b3227c((void*)this); } void dst() { g_m.lk(); ck(); fn_00b3227c(this); g_m.ul(); } void ds2() const { g_m.lk(); ((Sb_00b2f3c0*)this)->ck(); fn_00b3227c((void*)this); g_m.ul(); } void rel() { fn_0105b108(&rw_); int n = --m_16; fn_0105b068(&rw_); if (n == 0) { g_m.lk(); ck(); fn_00b3227c(this); g_m.ul(); } } void ad() { fn_0105b108(&rw_); m_16++; fn_0105b068(&rw_); } };
extern Sb_00b2f3c0 g_b[31];
extern "C" Sb_00b2f3c0* stub_q0_00b2f3c0(u32 i) { rw_ = 0; return g_b + i; }
u32 rw_; Sb_00b2f3c0 g_b[31]; Mx_00b2f3c0 g_m;
static inline void z1(Sb_00b2f3c0* p) { fn_00b3227c(p); }
static inline void z2(const Sb_00b2f3c0* p) { fn_00b3227c((void*)p); }
static inline void z3(void* p) { fn_00b3227c(p); }
static inline void z4(const void* p) { fn_00b3227c((void*)p); }
void f_00b2f3c0(volatile Sb_00b2f3c0* s) { g_m.lk(); if (fn_00b31d50(((Sb_00b2f3c0*)s)->m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } z1((Sb_00b2f3c0*)s); g_m.ul(); }
// as ._Z10f_00b2f3c0PV11Sb_00b2f3c0 00b2f3c0
