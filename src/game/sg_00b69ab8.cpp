#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct M44_00b69ab8 { V4 a, b, c, d; M44_00b69ab8& operator=(const M44_00b69ab8& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };
template <class T_00b69ab8> struct Vc_00b69ab8 { u32 c, n; T_00b69ab8* d; T_00b69ab8* begin() { return d; } T_00b69ab8* end() { return d + n; } u32 size() { return n; } T_00b69ab8* end2() { return begin() + size(); } };
struct Nn_00b69ab8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void upd(); }; struct Tt_00b69ab8 { char z[96]; M44_00b69ab8 a, b; Vc_00b69ab8<Nn_00b69ab8*> v; };
void f_00b69ab8(Tt_00b69ab8* t) { t->b = t->a; Nn_00b69ab8** e = t->v.begin(); Nn_00b69ab8** n = t->v.end(); while (e != n) (*e++)->upd(); }
// as ._Z10f_00b69ab8P11Tt_00b69ab8 00b69ab8
