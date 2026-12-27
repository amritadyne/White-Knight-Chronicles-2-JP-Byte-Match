extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct NU_00ae56d4 { u32 vt; u32 n4; u32 n8; }; NU_00ae56d4 nu __asm__("lbl_NU");
struct Ob_00ae56d4 { virtual void v0(); virtual void v1(); virtual int v2(int); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); };
struct Hd_00ae56d4 { u16 i, g; };
struct Tb_00ae56d4 { u32 vt; Ob_00ae56d4* o[8]; u16 g[8];  };
extern "C" { static __attribute__((noinline)) bool stub_fn_00ae53d8(void* a0, const void* a1) { bool r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
Ob_00ae56d4* f_00ae56d4(Tb_00ae56d4* t, const Hd_00ae56d4* h) { if (stub_fn_00ae53d8(t, h)) return (Ob_00ae56d4*)t->o[h->i]; return (Ob_00ae56d4*)&nu.n4; }
// as ._Z10f_00ae56d4P11Tb_00ae56d4PK11Hd_00ae56d4 00ae56d4
