#include "wkc2.h"
static inline u32 zi_000fe2fc(u32 v) { return v; } static inline void* zp_000fe2fc(u32 v) { return (void*)v; } struct Q { char p[2012]; u32 f; }; struct P { char p[21216]; Q q; }; struct S { char p[856012]; P* o; }; struct R { u32 z[2]; int t; }; extern "C" { int fn_000f53a0(Q*); } extern "C" static R* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" u32 fn_000fe2fc(S* s) { Q* q = s->o ? &s->o->q : 0; if (zi_000fe2fc((u32)(q)) == 0|| !(q->f & 2)) goto z; { R* r = stub_000f9420(s, 37); if (!r) goto z; int a = fn_000f53a0(q); int t = r->t - a; if (t >= 0) return t; } z: return 0; }
}
