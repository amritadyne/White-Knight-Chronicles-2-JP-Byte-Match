extern "C" void stub_any();
#include "wkc2.h"
struct B_00b06f58 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual int go(void*); };
struct Ar_00b06f58 { int c; u32 n; B_00b06f58** p; B_00b06f58** b() { return p; } B_00b06f58** e() { return p + n; } };
struct T_00b06f58 { int x[2]; Ar_00b06f58 a; };
void f_00b06f58(void* o, T_00b06f58* t) { Ar_00b06f58& a = t->a; for (B_00b06f58** i = a.b(), **e = a.e(); i != e; ++i) (*i)->go(o); }
// as ._Z10f_00b06f58PvP10T_00b06f58 00b06f58
