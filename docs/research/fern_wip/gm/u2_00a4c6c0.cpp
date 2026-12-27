#include "wkc2.h"
struct Cn { char z[148]; u32 (*m_148)(void*, u8*, int, int); };
static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
static Cn* __attribute__((noinline)) stub_00a4957c(u32) { Cn* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a401b4(u8*, u16);
extern "C" { void fn_00a44a18(u32*); void fn_00a402a4(u8*, u32); }
u32 f(Cn* c, void* x) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; if (c) { u8 b[4]; u32 k; fn_00a44a18(&k); fn_00a402a4(b, k); r = c->m_148(x, b, 4, 45); } stub_00a4a448(); return r; }
// as ._Z1fP2CnPv 00a4c6c0
