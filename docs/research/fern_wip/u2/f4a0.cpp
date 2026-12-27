#include "wkc2.h"
struct Sb { u32 z[4]; int m_16; u32 y[6]; void* m_44; u32 w[3]; };
extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_0105af08(void*, u64); void fn_0105af28(void*); int fn_00b31d50(void*); void fn_00b3227c(Sb*); int fn_00bcdc80(const char*); }
extern u32 rw_; extern Sb g_b[31]; extern u64 g_m[3];
u32 rw_; Sb g_b[31]; u64 g_m[3];
Sb* q0(u32 i) { rw_ = 0; return g_b + i; }
struct Lk { void* m; Lk(void* p) : m(p) { fn_0105af08(m, 0); } ~Lk() { fn_0105af28(m); } }; struct Lk2 { u64* m; Lk2(u64* p) : m(p) { fn_0105af08(m, 0); } ~Lk2() { fn_0105af28(m); } };
static inline void rl(Sb* s) { fn_0105af08(g_m, 0); if (fn_00b31d50(s->m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } fn_00b3227c(s);  fn_0105af28(g_m); }
void f(Sb* s) { fn_0105b108(&rw_); int n = --s->m_16; fn_0105b068(&rw_); if (n == 0) rl(s); }
// as ._Z1fP2Sb 00b2f4a0
