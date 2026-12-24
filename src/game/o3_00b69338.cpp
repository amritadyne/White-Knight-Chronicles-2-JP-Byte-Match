extern "C" void stub_any();
#include "wkc2.h"
struct B_00b69338 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual int go(); };
struct Ar_00b69338 { int c; u32 n; B_00b69338** p; B_00b69338** b() { return p; } B_00b69338** e() { return p + n; } };
struct T_00b69338 { int x[56]; Ar_00b69338 a; };
u32 f_00b69338(T_00b69338* t) { u32 r = 1; Ar_00b69338& a = t->a; for (B_00b69338** i = a.b(), **e = a.e(); i != e; ++i) r += (*i)->go(); return r; }
// as ._Z10f_00b69338P10T_00b69338 00b69338
