#include "wkc2.h"
struct S1 { char p[264]; void* m; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[108]; S0* o; }; extern "C" { extern G* g_004a1920_0; int fn_003d9078(void*, u32, short); void fn_003d8e68(void*, u32, short); int fn_003daf6c(void*, u32, short, int, int); int fn_003d8d60(void*, u32, short); }
extern "C" {
extern "C" void fn_004a1920(void* s, u32 a, u8 k, short v) { S0* o = g_004a1920_0->o; if (!o) return; S1* b = o->s; if (!b) return; void* m = b->m; if (v < 0) v = 0; switch (k) { case 1: fn_003d9078(m, a, v); break; case 2: fn_003d8e68(m, a, v); break; case 4: fn_003daf6c(m, a, v, 0, 0); break; case 3: fn_003d8d60(m, a, v); break; } }
}
