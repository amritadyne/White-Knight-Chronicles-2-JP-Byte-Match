#include "wkc2.h"
struct T16 { int v[4]; }; struct Rr { int m_0, m_4, m_8, m_12; int m_16[4]; int m_32[2]; char m_40[72]; char m_112[32]; int m_144; };
static int __attribute__((noinline)) stub_00a4163c(void*, int*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a4635c(void*, int*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a46304(void*, int*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a41278(void*, char*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(void* b, Rr* r) { stub_00a4163c(b, &r->m_0); stub_00a4163c(b, &r->m_4); stub_00a4163c(b, &r->m_8); stub_00a4163c(b, &r->m_12); u32 e = stub_00a4635c(b, r->m_16); if (e) return e; u32 f = stub_00a46304(b, r->m_32); if (f) return f; stub_00a41278(b, r->m_40, 72); stub_00a41278(b, r->m_112, 32); stub_00a4163c(b, &r->m_144); return 0; }
// as ._Z1fPvP2Rr 00a463cc
