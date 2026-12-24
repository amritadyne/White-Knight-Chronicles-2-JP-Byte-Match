extern "C" void stub_any();
#include "wkc2.h"
struct B { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual int go(); };
struct Ar { int c; u32 n; B** p; B** b() { return p; } B** e() { return p + n; } };
struct T { int x[56]; Ar a; };
u32 f(T* t) { u32 r = 1; Ar& a = t->a; for (B** i = a.b(), **e = a.e(); i != e; ++i) r += (*i)->go(); return r; }
// as ._Z1fP1T 00b69338
