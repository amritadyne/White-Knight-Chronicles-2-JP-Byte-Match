#include "wkc2.h"
struct Io_00a4f8d4 { u32 z[18]; int (*m_72)(u32, u16, int, void*); }; extern Io_00a4f8d4* g_01534420_; struct P_00a4f8d4 { u32 m_0; u32 z[2]; u32 m_12; u32 y[3]; u32 m_28; u32 x[6]; const void* m_56; u32 m_60; u32 w[14]; void* m_120; };
extern "C" { void fn_00a402a4(void*, u32); u32 fn_00a2e494(); static int __attribute__((noinline)) stub_00a4d86c(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } static u32 __attribute__((noinline)) stub_00a4ef04(void*, u32, u16, void*, u32, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
static inline int cv(u32 k) { switch (k) { case 0: return 0; case 1: return 21; case 2: return 21; } return 0; }
static inline int cw(u32 k) { int r = 0; if (k != 0) r = 21; return r; }
static inline int cx(int k) { if (k == 0) return 0; return 21; }
static inline int cy(int k) { int r = k ? 21 : 0; if (k == 0) r = 0; return r; }
static inline int cz(int k) { int r = 21; if (!k) r = 0; return k ? r : 0; }
u32 f_00a4f8d4(P_00a4f8d4* p) { const void* d = p->m_56; u32 k = p->m_60; if (p->m_12 > 2) return 2; u32 n = k + 72; char* b = (char*)__builtin_alloca(n); char* q = b; fn_00a402a4(q, p->m_28); q += 4; fn_00a402a4(q, fn_00a2e494()); q += 4; if (stub_00a4d86c(p->m_0) == 0) fn_00bc80a0(q, 0, 64); else if (g_01534420_ == 0 || g_01534420_->m_72(p->m_0 & 0x3fffffff, 0xffff, 0, q) != 0) return 52016; if (d && k) fn_00bc8580(q + 64, d, k); return stub_00a4ef04(p->m_120, p->m_12 == 0 ? 0 : p->m_12 == 1 ? 21 : 21, 0xffff, b, n, 192); }
// as ._Z10f_00a4f8d4P10P_00a4f8d4 00a4f8d4
