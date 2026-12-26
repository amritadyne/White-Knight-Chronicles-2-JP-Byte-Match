extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Db_00ae562c { virtual ~Db_00ae562c(); };
struct Tb_00ae562c { u32 vt; Db_00ae562c* o[8]; u16 g[8];  };
void f_00ae562c(Tb_00ae562c* t) { for (int i = 0; i < 8; i++) { if (t->o[i]) { delete t->o[i]; t->o[i] = 0; t->g[i] = 0; } } }
// as ._Z10f_00ae562cP11Tb_00ae562c 00ae562c
