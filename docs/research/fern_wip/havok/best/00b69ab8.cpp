#include "wkc2.h"
template <class T> struct Ar { T* d; u8 n; s8 cap; T& operator[](s8 i) { return d[i]; } };
typedef __vector float vf;
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void go(); };
struct AA { s8 cap; u32 n; O** a; O** b() { return a; } O** e() { return a + n; } };
struct M4 { vf v[4]; M4& operator=(const M4& o) { vf a = o.v[0], b = o.v[1], c = o.v[2], d = o.v[3]; v[0] = a; v[1] = b; v[2] = c; v[3] = d; return *this; } M4(const M4& o) { v[0] = o.v[0]; v[1] = o.v[1]; v[2] = o.v[2]; v[3] = o.v[3]; } M4(){} };
struct T { int z[24]; M4 a; M4 b; AA l; void go(); void cp() { b = a; } };
struct T2 { int z[24]; vf a[4]; vf b[4]; AA l; };
extern "C" void fn_00b69ab8(T* t) { AA* l = &t->l; M4 x(t->a); t->b = x; O** e = l->e(); for (O** p = l->b(); e != p; p++) (*p)->go(); }
// as .fn_00b69ab8 00b69ab8
