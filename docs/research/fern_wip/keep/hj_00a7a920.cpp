#include "wkc2.h"
struct Th { Th* m_0; Th* m_4; int z; int m_12; s16 m_16; s16 m_18; int y; void* m_24; int m_28; int x; int m_36; int w[7]; void (*m_68)(int, int); }; struct Gg { int z[5]; Th* m_20; }; extern "C" { extern Gg g_01534a84_; Th* fn_00a799c0(int, const char*); }
static void __attribute__((noinline)) stub_00a92520() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a91634() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00aa47f0(void*) { __asm__ volatile ("" : : : "memory"); }
static inline void rm(Th* t) { if (t->m_0 != t) { t->m_0->m_4 = t->m_4; t->m_4->m_0 = t->m_0; t->m_4 = t; t->m_0 = t; } }
static inline void ad(Th** h, Th* t) { t->m_4 = (Th*)h; t->m_0 = *h; t->m_0->m_4 = t; t->m_4->m_0 = t; }
static inline void ad2(Th* h, Th* t) { Th* n = h->m_0; t->m_4 = h; t->m_0 = n; n->m_4 = t; t->m_4->m_0 = t; }
void f(int k) { do { Th* t = fn_00a799c0(k, "Free"); if (!t) return; stub_00a92520(); if (--t->m_16 > 0) { stub_00a91634(); return; } void* a = t->m_24; void (*cb)(int, int) = t->m_68; int n = t->m_18; int b = t->m_28; int c = t->m_36; t->m_12 = 0; rm(t); ad(&g_01534a84_.m_20, t); stub_00a91634(); if (a) { b = 0; stub_00aa47f0(a); } if (cb) cb(b, c); k = n; } while (k >= 0); }
// as ._Z1fi 00a7a920
