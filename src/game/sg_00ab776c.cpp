#include "wkc2.h"
struct Rq_00ab776c { char z[20]; u32 m_20, m_24; }; struct Rm_00ab776c { char z[220]; u32 m_220; char y[48]; char* m_272; }; struct Ap_00ab776c { u32 a[4]; void (*m_16)(void*, void*, u32); }; extern Ap_00ab776c g_0141c5d8_; extern "C" void fn_00bc8580(void*, const void*, u32); struct Hh_00ab776c { u32 h; };
#define LK(x) __builtin_expect(!!(x), 1)
static inline void un(const int&) {}
template<class T_00ab776c> static inline void uu(const T_00ab776c&) {}
bool f_00ab776c(Rm_00ab776c* c, u16* h, int i, void* s, Rq_00ab776c* r) { (void)&h; char* d = c->m_272 + i * c->m_220; if (LK(r->m_20 >= 4096)) g_0141c5d8_.m_16(d, s, r->m_20); else fn_00bc8580(d, s, r->m_20); r->m_24 = r->m_20; return true; }
// as ._Z10f_00ab776cP11Rm_00ab776cPtiPvP11Rq_00ab776c 00ab776c
