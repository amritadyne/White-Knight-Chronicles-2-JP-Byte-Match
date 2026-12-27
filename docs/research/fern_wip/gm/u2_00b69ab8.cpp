#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct M44 { V4 a, b, c, d; M44& operator=(const M44& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };
template <class T> struct Vc { u32 c, n; T* d; T* begin() { return d; } T* end() { return d + n; } u32 size() { return n; } T* end2() { return begin() + size(); } };
struct Nn { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void upd(); }; struct Tt { char z[96]; M44 a, b; Vc<Nn*> v; };
void f(Tt* t) { t->b = t->a; Nn** e = t->v.begin(); Nn** n = t->v.end(); while (e != n) (*e++)->upd(); }
// as ._Z1fP2Tt 00b69ab8
