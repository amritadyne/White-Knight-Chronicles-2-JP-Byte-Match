extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Ob_00ae5ba0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual bool v6(); int fd; };
extern "C" { int fn_01058a48(int, s64, int, u64*); int fn_01058aa8(int, void*, u64, u64*); }
u32 f_00ae5ba0(Ob_00ae5ba0* o) { if (!o->v6()) return 0; u64 p = 0; fn_01058a48(o->fd, 0, 1, &p); return p; }
// as ._Z10f_00ae5ba0P11Ob_00ae5ba0 00ae5ba0
