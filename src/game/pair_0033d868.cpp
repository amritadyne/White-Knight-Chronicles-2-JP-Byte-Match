#include "wkc2.h"
struct C2 { u32 a, b; }; struct S1b { char p[264]; void* a264; void* a; void* b; }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; }; extern "C" extern Gb* g_0033d868_0; extern "C" { u32 fn_003fccc8(void*, int); int fn_003a106c(void*); int fn_003a1110(void*, u32); void fn_0003fab4(C2*, int); int fn_003fa330(void*, int); }
extern "C" {
extern "C" int fn_0033d868(C2* s, int n) { S1b* g = g_0033d868_0->o->s; void* q = g->b; void* m = g->a; u32 k = fn_003fccc8(q, 0); int a = fn_003a106c(m); int b = fn_003a1110(m, k); if (n > 0) fn_0003fab4(s++, (u8)a); if (n > 1) fn_0003fab4(s++, (u8)b); int c = fn_003fa330(q, 0); if (n > 2) fn_0003fab4(s, (u16)c); return 1; }
}
