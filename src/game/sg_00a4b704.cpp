#include "wkc2.h"
struct Vf_00a4b704 { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn_00a4b704 { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
struct Cm_00a4b704 { char z0[8]; int m_8; char z1[108]; void* m_120; char z2[16]; u32 (*m_140)(u32, u32); char z3[8]; u32 (*m_152)(void*, u32, u32, void*, u32); char z4[12]; u32 (*m_168)(void*, u32); u32 (*m_172)(void*, u32); u32 (*m_176)(void*, u32); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cm_00a4b704* __attribute__((noinline)) stub_00a4957c(u32) { Cm_00a4b704* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a401b4(u8*, u16);
extern "C" void fn_00a40114(u8*, u8);
struct Sg_00a4b704 { const void* p; u32 n; }; struct Ms_00a4b704 { Sg_00a4b704 s[8]; u32 tot; int cnt; void push(const void* p, u32 n) { if (cnt <= 7) { s[cnt].p = p; s[cnt].n = n; tot += n; cnt++; } } void pop() { cnt--; tot -= s[cnt].n; } };
u32 f_00a4b704(u32 h, u32 s, u32 e2, const void* q, u32 u, Ms_00a4b704* m, int t) { if (!m || m->tot > 1400 || !q || s > e2) return 2; u32 e = stub_00a4a400(); if (!e) { u32 r = 2; Cm_00a4b704* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[3]; int l; u8 n = (e2 - s) / 8 + 1; u32 x = c->m_168(c, u); if (s) { fn_00a40114(b, n | 128); fn_00a401b4(b + 1, s); l = 3; } else { fn_00a40114(b, n); l = 1; } m->push(q, (u8)n); m->push(b, l); r = c->m_152((void*)x, t ? 54 : 53, 0xffff, m, u); m->pop(); m->pop(); } } stub_00a4a448(); e = r; } return (u32)e; }
// as ._Z10f_00a4b704jjjPKvjP11Ms_00a4b704i 00a4b704
