extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Ob; struct Hd { u16 i, g; };
struct Sy { virtual void v0(); virtual void v1(); virtual Ob* v2(int); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); };
extern "C" { static __attribute__((noinline)) Sy* fn_00ae582c() { Sy* r; __asm__("" : "=r"(r)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Hd fn_00ae54ac(Sy* s, Ob* o) { stub_any(); __asm__ volatile("" : : "r"(s), "r"(o)); return Hd(); } }
Hd f(int a) { return fn_00ae54ac(fn_00ae582c(), fn_00ae582c()->v2(a)); }
// as ._Z1fi 00ae58d0
