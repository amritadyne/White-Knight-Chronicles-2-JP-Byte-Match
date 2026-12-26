extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Db_00ae557c { virtual ~Db_00ae557c(); };
struct Hd_00ae557c { u16 i, g; };
struct Tb_00ae557c { u32 vt; Db_00ae557c* o[8]; u16 g[8];  };
extern "C" { static __attribute__((noinline)) bool stub_fn_00ae53d8(void* a0, const void* a1) { bool r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
void f_00ae557c(Tb_00ae557c* t, const Hd_00ae557c* h) { if (stub_fn_00ae53d8(t, h)) { delete t->o[h->i]; t->o[h->i] = 0; t->g[h->i] = 0; } }
// as ._Z10f_00ae557cP11Tb_00ae557cPK11Hd_00ae557c 00ae557c
