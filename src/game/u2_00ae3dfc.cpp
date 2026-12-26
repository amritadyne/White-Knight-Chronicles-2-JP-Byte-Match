extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Ob_00ae3dfc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual u32 v15(void*, u32); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); u32 y[2]; bool sw; };
u32 f_00ae3dfc(Ob_00ae3dfc* o, void* d, u32 n) { u32 r = o->v15(d, n); if (o->sw) { u8* p = (u8*)d; u8* q = p + n - 1; u32 h = n / 2; for (u32 i = 0; i < h; i++) { u8 a = p[i]; p[i] = p[n - 1 - i]; p[n - 1 - i] = a; } } return r; }
// as ._Z10f_00ae3dfcP11Ob_00ae3dfcPvj 00ae3dfc
