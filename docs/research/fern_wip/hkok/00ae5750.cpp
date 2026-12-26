extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Ob { virtual void v0(); virtual void v1(); virtual int v2(int); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); };
struct Hd { u16 i, g; };
struct Tb { u32 vt; Ob* o[8]; u16 g[8];  };
void f(Tb* t) { for (int i = 0; i < 8; i++) if (t->o[i]) t->o[i]->v15(); }
// as ._Z1fP2Tb 00ae5750
