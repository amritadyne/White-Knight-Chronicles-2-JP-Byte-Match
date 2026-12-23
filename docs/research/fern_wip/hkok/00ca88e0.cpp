extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual int go(const void*, int); };
struct T { int vt; int z; V* s; char* b; int n; int cap; int fl() { int k = n; int i = 0; if (s) { while (i < k) { int r = s->go(b + i, k - i); i += r; if (r == 0) return i; } n = 0; } return i; } };
extern "C" void fn_00c86d2c(void*, const void*, int);
extern "C" int fn_00ca88e0(T* t, const char* p, int n) { int l = n; int a = t->cap - t->n; while (l > a) { fn_00c86d2c(t->b + t->n, p, a); l -= a; t->n += a; int k = t->n; int r = t->fl(); if (r != k) return n - l; p += a; a = t->cap - t->n; } fn_00c86d2c(t->b + t->n, p, l); t->n += l; return n; }
// as .fn_00ca88e0 00ca88e0
