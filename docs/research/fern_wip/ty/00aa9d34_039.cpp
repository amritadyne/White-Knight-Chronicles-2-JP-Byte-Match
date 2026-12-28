// flags: -O2
#include "wkc2.h"
extern int g_0141c3d0_[]; extern void *g_014324a8_[], *g_014324b0_[]; extern "C" void fn_00ab5c10(void*, const char*, int, const char*, ...);
struct Cx { char b[316]; }; struct Tc { int id; Cx* p; int n; int i; }; struct Fs { int z; Tc* m_4; int m_8; int m_12; }; extern "C" { extern Fs g_0153abd0_; int fn_00aacba8(); }
static inline Tc* cur() { int id = fn_00aacba8(); Tc* p = g_0153abd0_.m_4; u32 h__ = (u32)p; for (int i = 0; i < g_0153abd0_.m_8; i++, p++) if (p->id == id) return ((Tc*)h__); return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
int f() { Tc* c = cur(); if (c->i + 1 >= c->n) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 252, "'%sPushContext' context stack overflow\n", g_014324b0_[0]); return 0; } __builtin_memcpy(&c->p[c->i + 1], &c->p[c->i], 316); c->i++; return 1; }
// as ._Z1fv 00aa9d34
