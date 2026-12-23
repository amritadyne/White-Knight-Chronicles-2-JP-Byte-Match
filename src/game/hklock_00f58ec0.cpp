extern "C" void stub_any();
#include "wkc2.h"
struct T_00f58ec0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual int cnt(u8); int z[4]; int n; };
extern "C" int fn_00f58ec0(T_00f58ec0* t) { int s = 0; int n = t->n; for (u8 i = 0; i < n; i++) s += t->cnt(i); return s; }
// as .fn_00f58ec0 00f58ec0
