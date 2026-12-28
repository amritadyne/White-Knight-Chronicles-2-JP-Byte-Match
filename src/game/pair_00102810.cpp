#include "wkc2.h"
template<class T> struct IL { u32 v; IL() {} IL(T* p) : v((u32)p) {} operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };
inline bool Bx(int v) { return v; } struct F { u32 a:29; u32 b:1; u32 c:2; }; struct X { char p[2012]; F f; }; struct M { char p[21216]; X x; X* gx() { return &x; } }; struct TT { u32 z[2]; int k; }; struct S { char p[578800]; int a, b; char q[277204]; M* m; X* gx() { return m ? &m->x : 0; } }; extern "C" { int fn_000f53a0(X*); void fn_00144ae4(u32, int); } extern "C" static TT* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { TT* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void fn_00102810(S* s, int v) { TT* t = stub_000f9420(s, 10); if (!t) return; IL<X> x = s->gx(); if (x && x->f.b) { if (t->k == 0) { s->a = v; return; } int r = v + fn_000f53a0(x); s->a = v; s->b = r; fn_00144ae4((u32)r, -1); } else { t->k = 1; s->b = v; } }
}
