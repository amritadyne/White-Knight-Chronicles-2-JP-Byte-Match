#include "wkc2.h"
extern "C" { void* fn_00bccc50(void*, u32, int); }
struct E_00c47fe8 { u32 z[12]; }; struct A_00c47fe8 { void* m; E_00c47fe8* p; int n; };
extern "C" int fn_00c47fe8(A_00c47fe8* a, int n) { if (a->m) { if (a->p) return 0; E_00c47fe8* t = (E_00c47fe8*)fn_00bccc50(a->m, n * 48, 1); a->p = t; if (!t) return 0; a->n = n; return 1; } return 0; }
// as .fn_00c47fe8 00c47fe8
