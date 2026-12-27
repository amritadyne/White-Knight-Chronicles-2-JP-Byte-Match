#include "wkc2.h"
struct Ctl { u32 put, get; }; struct Gg { int z; Ctl* c; u32 g, p; }; struct Th { char z[8]; int m_8[10]; u8 m_48; }; extern "C" { void fn_0105af08(void*, u64); void fn_0105af28(void*); Ctl* fn_01058d68(); void fn_0105aba8(u32, void*); void fn_00bcc1d0(const char*, ...); void fn_00b78678(); void fn_00b795c8(); extern Gg g_01550424_; }
static inline void us(u32 n) { __asm__ volatile("sc"); }
static inline void slp(u64 n) { register u64 a __asm__("11") = 141; register u64 b __asm__("3") = n; __asm__ volatile("sc" : "+r"(b), "+r"(a) : : "r0","r12","r4","r5","r6","r7","r8","r9","r10","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); }
static inline bool st(Th* p) { fn_0105af08(p->m_8, 0); bool b = p->m_48; fn_0105af28(p->m_8); return b; }
void f(Th* p) { u32 n = 0; u32 q = (u32)p->m_8; top: { fn_0105af08((void*)q, 0); u8 b = p->m_48; fn_0105af28((void*)q); if (b) { g_01550424_.c = fn_01058d68(); slp(50); n++; if (n >= 20000) { fn_0105aba8(g_01550424_.c->get, &g_01550424_.g); fn_0105aba8(g_01550424_.c->put, &g_01550424_.p); if (n == 20000) { fn_00bcc1d0("get=%u(%u) ", g_01550424_.g, g_01550424_.c->get); fn_00bcc1d0("put=%u(%u)\n", g_01550424_.p, g_01550424_.c->put); fn_00b78678(); fn_00b795c8(); } } goto top; } } }
// as ._Z1fP2Th 00b076a4
