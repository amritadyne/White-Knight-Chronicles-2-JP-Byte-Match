#include "wkc2.h"
struct Ob { bool a, b1, b2, c; int id; bool f; char p[223]; void* k; };
extern "C" { extern u32 g_any; extern struct Gs { char p[180]; Ob* o; } gs_0048b170; int fn_0037a360(void*); void* fn_0037a3c4(void*, int); int fn_00038f84(void*); int fn_000394a4(void*, void*); int fn_00038fc0(void*, void*, int); int fn_0003928c(void*, void*); int fn_00039a08(void*); int __attribute__((noinline)) stub_004880e0(Ob* a) { g_any++; return g_any; }
extern char str_0142be64[];
int fn_0048b170(Ob* o, void* b, void* c, u32 d) {  if (!b || !c || !d) return 0; if (!(fn_0037a360(b) & 0xff)) return 0; char s[2096] __attribute__((aligned(8))); stub_004880e0(o);
o->b1 = false;
o->b2 = false;
o->f = false;
o->a = true;
o->id = -1;
o->k = b; gs_0048b170.o = o; fn_00038f84(s); fn_000394a4(s, (void*)str_0142be64); fn_00038fc0(s, c, d); fn_0003928c(s, fn_0037a3c4(b, 1)); fn_00039a08(s);
gs_0048b170.o = 0;
return 1; }
}
