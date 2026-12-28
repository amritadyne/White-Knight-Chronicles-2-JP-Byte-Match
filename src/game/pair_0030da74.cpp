#include "wkc2.h"
struct FH; struct DD_ { char p[8596]; }; extern "C" { void fn_000368d4(FH*, int); int fn_00035700(void*); void* fn_00035e88(const char*, FH*); void fn_00035ad4(void*); void fn_00035734(void*, void**, u32*); void fn_0052048c(DD_*, void*, u32, bool); void fn_00520058(DD_*, void*, u32); void fn_0051fc84(DD_*, void*, u32); }
struct FH { char p[24]; void* h; int st() { int r = fn_00035700(h); if (h == (void*)-1) r = 0; return r; } void close() { if (h != (void*)-1) { fn_00035ad4(h); h = (void*)-1; } } void* data() { void* d = 0; u32 n; fn_00035734(h, &d, &n); return d; } u32 size() { void* d = 0; u32 n; fn_00035734(h, &d, &n); return n; } };
struct T { u32 z0, z1, z2; const char* n[3]; FH f[3]; DD_ d; FH* get(int k) { FH* a[3] = { &f[0], &f[1], &f[2] }; return a[k - 1]; } };
struct P { virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual u16 v24(); virtual void w7(); virtual void w8(); virtual void w9(); virtual void w10(); virtual void w11(); virtual void w12(); virtual void w13(); virtual void w14(); virtual T* v60(); virtual void w16(); virtual int v68(); virtual int v72(); virtual void w19(); virtual void w20(); virtual void w21(); virtual void w22(); virtual void w23(); virtual void w24(); virtual void w25(); virtual void w26(); virtual void w27(); virtual void w28(); virtual void w29(); virtual void w30(); virtual void w31(); virtual T* v128(); };
static inline int ok2(FH* f) { if (f->h == (void*)-1) return 0; if (!fn_00035700(f->h)) return 0; return f->h != (void*)-1; }
static inline void ld(T* t, int k) { FH* f = &t->f[k]; fn_000368d4(f, 0); const char* n = t->n[k]; if (n && *n) { if (!ok2(f)) f->h = fn_00035e88(n, f); } }
static inline bool em(const char* s) { return !s || !*s; }
static inline void lda(T* t) { ld(t, 0); ld(t, 1); ld(t, 2); }
struct S { char p[332]; P* a[8]; int n; };
extern "C" void fn_0030da74(S* s) { P** e = s->a; int n = s->n; for (int i = 0; i != n; i++, e++) { P* p = *e; if (p && p->v24() == 30) { int m = p->v72(); T* a = p->v60(); T* b = p->v128(); if (a) { for (int j = 0; j != m; j++, a++) lda(a); } if (b) lda(b); } } }
