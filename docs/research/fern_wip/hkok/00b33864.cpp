extern "C" void stub_any();
#include "wkc2.h"
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); int fn_0105b268(void*); void fn_00bcc1d0(const char*, int); }
struct E { int a, b; u8 k; }; struct T { u32 n; int x; E* d; int y[4]; u32 i; int m[6]; int m2[6]; int c[2]; int c2[2]; int k; };
static inline void up(T* t) { int r = fn_0105af08(t->m2, 0); if (r) fn_00bcc1d0("a", r); t->k++; r = fn_0105b268(t->c); if (r) fn_00bcc1d0("b", r); r = fn_0105af28(t->m2); if (r) fn_00bcc1d0("c", r); }
static inline void nx(T* t, u8 v) { fn_0105af08(t->m, 0); E* e = &t->d[t->i]; t->i = (t->i + 1) % t->n; e->k = v; fn_0105af28(t->m); }
void f(T* t, u8 v) { nx(t, v); up(t); }
// as ._Z1fP1Th 00b33864
