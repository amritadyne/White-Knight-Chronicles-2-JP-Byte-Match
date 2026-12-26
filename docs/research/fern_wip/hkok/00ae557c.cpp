extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Db { virtual ~Db(); };
struct Hd { u16 i, g; };
struct Tb { u32 vt; Db* o[8]; u16 g[8];  };
extern "C" { static __attribute__((noinline)) bool fn_00ae53d8(void* a0, const void* a1) { bool r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
void f(Tb* t, const Hd* h) { if (fn_00ae53d8(t, h)) { delete t->o[h->i]; t->o[h->i] = 0; t->g[h->i] = 0; } }
// as ._Z1fP2TbPK2Hd 00ae557c
