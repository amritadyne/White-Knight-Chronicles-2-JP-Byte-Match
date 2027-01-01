#include "wkc2.h"
struct Ob { u32 a, b; void* k; u32 c, d; char q[24]; bool z; };
extern "C" { extern u32 g_any; extern struct Gs { Ob* o; } gs_0049ce3c; int fn_0037a360(void*); void* fn_0037a3c4(void*, int); int fn_00038f84(void*); int fn_000394a4(void*, void*); int fn_00038fc0(void*, void*, int); int fn_0003928c(void*, void*); int fn_00039a08(void*); int __attribute__((noinline)) stub_0049c4fc(Ob* a) { g_any++; return g_any; }
extern char str_0142c5fc[];
int fn_0049ce3c(Ob* o, void* b, void* c, u32 d) {  if (!b || !c || !d) return 0; if (!(fn_0037a360(b) & 0xff)) return 0; char s[2096] __attribute__((aligned(8))); stub_0049c4fc(o);
o->c = o->a; o->d = o->b;
o->k = b; gs_0049ce3c.o = o; fn_00038f84(s); fn_000394a4(s, (void*)str_0142c5fc); fn_00038fc0(s, c, d); fn_00039a08(s);
gs_0049ce3c.o = 0;
o->c = 0;
o->d = 0;
o->z = true;
return 1; }
}
