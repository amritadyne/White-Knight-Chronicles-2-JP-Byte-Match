#include "wkc2.h"
struct Cn { char z[160]; u32 (*m_160)(u32, void*, void*, void*, void*); };
static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
static Cn* __attribute__((noinline)) stub_00a4957c(u32) { Cn* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a401b4(u8*, u16);
u32 f(u32 h, void* a, void* b, void* d, void* g) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) r = c->m_160(h, a, b, d, g); stub_00a4a448(); return r; }
// as ._Z1fjPvS_S_S_ 00a4b104
