#include "wkc2.h"
struct Dv { int m_0, m_4; char z[264]; int m_272, m_276; char y[32]; void* m_312; }; struct Rc { int id; Dv* m_4; u32 m_8; int m_12; }; struct Gr { u32 a; Rc* m_4; int m_8, m_12; }; extern Gr g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5f84();static inline Rc* fi() { int t = fn_00aacba8(); Rc* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv* dv() { Rc* r = fi(); return &r->m_4[r->m_12]; }
extern "C" int fn_00ab0f9c(int, const char*);
static int __attribute__((noinline)) stub_00aaba8c(int, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(int v) { Dv* d = dv(); if (v >= 0) { if (fn_00ab0f9c(v, "SetCurQueue") >= 0) d->m_0 = v; } else d->m_0 = -1; }
// as ._Z1fi 00aaa0b4
