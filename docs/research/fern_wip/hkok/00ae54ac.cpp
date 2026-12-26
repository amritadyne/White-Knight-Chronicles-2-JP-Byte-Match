extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); };
struct Hd { u16 i, g; Hd() : i(0), g(0) {} Hd(u16 a, u16 b) : i(a), g(b) {} };
struct Tb { u32 vt; Ob* o[8]; u16 g[8]; };
extern "C" { static __attribute__((noinline)) int fn_00ae53b0() { int r; __asm__("" : "=r"(r)); stub_any(); return r; } }
Hd f(Tb* t, Ob* o) { for (u32 i = 0; i < 8; i++) if (!t->o[i]) { t->o[i] = o; u16 g = fn_00ae53b0(); t->g[i] = g; return Hd(i, g); } return Hd(0, 0); }
// as ._Z1fP2TbP2Ob 00ae54ac
