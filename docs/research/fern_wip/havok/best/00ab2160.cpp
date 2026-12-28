#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct V4 { s64 a[4]; }; struct Nd { Nd* m_0; int y; V4 m_8; int m_40; }; struct Pp { char z[664]; Nd* m_664; int m_668; }; struct Gg { int z[6]; volatile int m_24; Nd* m_28; }; extern "C" extern Gg g_0153d1d0_;
static void __attribute__((noinline)) stub_00aac798() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00aac86c() { __asm__ volatile ("" : : : "memory"); }
static inline Nd* al() { g_0153d1d0_.m_24--; Nd* e = g_0153d1d0_.m_28; g_0153d1d0_.m_28 = e->m_0; return e; }
static inline void gt(Pp* p, const V4* w) { Nd* e = g_0153d1d0_.m_28; g_0153d1d0_.m_24--; g_0153d1d0_.m_28 = e->m_0; e->m_8 = *w; e->m_0 = p->m_664; e->m_40 = 0; p->m_664 = e; }
int f(Pp* p, const V4* v, int n) { stub_00aac798(); while (p->m_664) { Nd* e = p->m_664; g_0153d1d0_.m_24++; p->m_664 = e->m_0; e->m_0 = g_0153d1d0_.m_28; g_0153d1d0_.m_28 = e; } p->m_668 = 0; if (g_0153d1d0_.m_24 <= n) { stub_00aac86c(); if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 845, "empty branch slot (%d)\n", n); return 0; } for (int i = n - 1; i >= 0; i--) { Nd* e = al(); e->m_8 = v[i]; e->m_40 = 0; e->m_0 = p->m_664; p->m_664 = e; } stub_00aac86c(); return 1; }
// as ._Z1fP2PpPK2V4i 00ab2160
