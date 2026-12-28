// flags: -O2
#include "wkc2.h"
struct Ms { const void* a; u32 b; u8* c; u32 d; char z[48]; int tot; int cnt; };  struct Qk { u32 m_0; int m_4; char* m_8; }; struct Tq { char z[12]; Qk* m_12; }; struct Cv { char z[120]; Tq* m_120; }; struct Gv { char z[32]; u32 (*m_32)(u32, int, int, int, void*, void*); char y[36]; u32 (*m_72)(u32, int, int, int, int, Ms*, int*); }; extern "C" { extern Gv* g_01531668_; }
static Cv* __attribute__((noinline)) stub_00a4957c(u32) { Cv* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a5265c(Tq*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" int fn_00a40114(u8*, u8);
extern "C" int fn_00a401b4(u8*, u16);
u32 f(Tq* t, const void* q, u32 n, u32 y) { if (stub_00a5265c(t) != 1) return 2; Qk* q_ = t->m_12; if (!q_) return 3; if (!g_01531668_) return 7; u8 b[4]; int k; Ms m; fn_00a40114(b, y); fn_00a401b4(b + 1, n); m.c = b; m.a = q; m.b = n; m.d = 3; m.tot = n + 3; m.cnt = 2; u32 r = g_01531668_->m_72(q_->m_0, q_->m_8, 57344, 0, 0, &m, &k); if (r) return r; if (k == 0) return 301; return 0; }
// as ._Z1fP2TqPKvjj 00a52c10
