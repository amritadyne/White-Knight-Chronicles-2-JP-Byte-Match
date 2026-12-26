extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Db { virtual ~Db(); };
struct Tb { u32 vt; Db* o[8]; u16 g[8];  };
void f(Tb* t) { for (int i = 0; i < 8; i++) { if (t->o[i]) { delete t->o[i]; t->o[i] = 0; t->g[i] = 0; } } }
// as ._Z1fP2Tb 00ae562c
