#include "wkc2.h"
struct Vv { char z[120]; int m_120; char y[52]; u32 (*m_176)(Vv*, void*); }; extern "C" u32 fn_00a4957c(void*);
static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
u32 f(void* p, void* o) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Vv* q = (Vv*)fn_00a4957c(p); if (q && o && q->m_120) r = q->m_176(q, o); stub_00a4a448(); return r; }
// as ._Z1fPvS_ 00a4ac80
