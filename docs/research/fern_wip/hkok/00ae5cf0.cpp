extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual bool v6(); int fd; };
extern "C" { int fn_01058a48(int, s64, int, u64*); int fn_01058aa8(int, void*, u64, u64*); }
u32 f(Ob* o, void* d, u32 n) { if (!o->v6()) return 0; u64 p = 0; fn_01058aa8(o->fd, d, n, &p); return p; }
// as ._Z1fP2ObPvj 00ae5cf0
