#include "wkc2.h"
struct E { double d[33]; }; struct S { void* h; void* p; int n; }; extern "C" void* fn_00bccc50(void*, u32, int); 
extern "C" int fn_009654b0(S* s, int n) { if (!s->h) return 0; if (s->p) return 0; s->p = fn_00bccc50(s->h, sizeof(E) * n, 1); if (!s->p) return 0; s->n = n; return 1; }
