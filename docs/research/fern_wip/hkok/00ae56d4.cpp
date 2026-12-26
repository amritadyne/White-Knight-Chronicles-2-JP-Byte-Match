extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct NU { u32 vt; u32 n4; u32 n8; }; NU nu __asm__("lbl_NU");
struct Ob { virtual void v0(); virtual void v1(); virtual int v2(int); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); };
struct Hd { u16 i, g; };
struct Tb { u32 vt; Ob* o[8]; u16 g[8];  };
extern "C" { static __attribute__((noinline)) bool fn_00ae53d8(void* a0, const void* a1) { bool r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
Ob* f(Tb* t, const Hd* h) { if (fn_00ae53d8(t, h)) return (Ob*)t->o[h->i]; return (Ob*)&nu.n4; }
// as ._Z1fP2TbPK2Hd 00ae56d4
