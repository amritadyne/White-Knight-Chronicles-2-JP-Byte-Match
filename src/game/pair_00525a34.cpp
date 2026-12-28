#include "wkc2.h"

struct EE { char p[64]; int h; char q[12]; int v; char r[12]; }; struct TT { char p[64]; int h; char q[28]; char k[112]; }; struct M { char p[452]; TT* t; }; struct RR { int v; }; extern "C" static u16 __attribute__((noinline)) stub_00524d9c(s64 p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" RR fn_00525a34(M* m, s64 a) { RR r;  if (({ bool c_ = (int)a == -1; c_; })) { r.v = -1; return r; } u16 x = stub_00524d9c(a); TT* t = &m->t[x]; int h = t->h; if ((int)t->k == h) { r.v = -1; return r; } r.v = ((EE*)h)->v; return r;  }
}

