#include "wkc2.h"
struct M4 { u32 a[16]; }; struct G { char p[520]; M4 a, b; }; extern "C" { extern G* g_014313c4; void fn_00a1c658(M4* a, M4* b) { *a = g_014313c4->a; *b = g_014313c4->b; } }