#include "wkc2.h"
struct Sb;
extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_0105af08(u32, u64); void fn_0105af28(u32); int fn_00b31d50(u32); void fn_00b3227c(u32); int fn_00bcdc80(const char*); }
struct Mx { u64 x[3]; void lk() { fn_0105af08((u32)x, 0); } void ul() { fn_0105af28((u32)x); } };
struct Sb { u32 z[4]; int m_16; u32 y[6]; u32 m_44; u32 w[3]; void ck() { if (fn_00b31d50(m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } } void dst() { ck(); fn_00b3227c((u32) this); } };
extern u32 rw_; extern Sb g_b[31]; extern Mx g_m;
u32 rw_; Sb g_b[31]; Mx g_m;
Sb* q0(u32 i) { rw_ = 0; return g_b + i; }
void f(Sb* s) { g_m.lk(); s->dst(); g_m.ul(); }
// as ._Z1fP2Sb 00b2f3c0
