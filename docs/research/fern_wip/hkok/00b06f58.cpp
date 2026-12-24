extern "C" void stub_any();
#include "wkc2.h"
struct B { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual int go(void*); };
struct Ar { int c; u32 n; B** p; B** b() { return p; } B** e() { return p + n; } };
struct T { int x[2]; Ar a; };
void f(void* o, T* t) { Ar& a = t->a; for (B** i = a.b(), **e = a.e(); i != e; ++i) (*i)->go(o); }
// as ._Z1fPvP1T 00b06f58
