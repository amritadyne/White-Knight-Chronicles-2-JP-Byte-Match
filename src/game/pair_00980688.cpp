#include "wkc2.h"
extern "C" struct P { int k; u8 v; char z[3]; }; struct T { P e[6]; }; extern "C" extern const T g_00980688_0; extern "C" { int fn_00980688(void* s, int k) { T t = g_00980688_0; for (P* e = t.e; e->k; e++) if (e->k == k) return e->v; return 1; } }
