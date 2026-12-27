#include "wkc2.h"
struct Cn_00a4c6c0 { char z[148]; u32 (*m_148)(void*, u8*, int, int); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4c6c0* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4c6c0* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a401b4(u8*, u16);
extern "C" { void fn_00a44a18(u32*); void fn_00a402a4(u8*, u32); }
u32 f_00a4c6c0(Cn_00a4c6c0* c, void* x) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; if (c) { u8 b[4]; u32 k; fn_00a44a18(&k); fn_00a402a4(b, k); r = c->m_148(x, b, 4, 45); } stub_00a4a448(); return r; }
// as ._Z10f_00a4c6c0P11Cn_00a4c6c0Pv 00a4c6c0
