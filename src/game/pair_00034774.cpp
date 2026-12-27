#include "wkc2.h"
struct S { void* z[2]; const char* n; }; extern "C" const char* fn_00bc34b0(const char*, const char*); 
extern "C" int fn_00034774(S* s) { if (s) { __typeof__(s->n) x_0 = s->n; const char* p = x_0; if (p) { int n; n = 0; for (;;) { p = fn_00bc34b0(p, "/"); if (!p) break; p++; n++; } if (n > 1) return 1;}} return 0; }
