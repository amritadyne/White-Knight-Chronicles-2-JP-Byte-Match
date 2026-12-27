#include "wkc2.h"
struct S { char p0[36]; u32 n; const u16* p; };
extern "C" u32 fn_00442f54(S* s, u32 x) { u32 c = 0; u32 n = s->n; const u16* p = s->p; for (u32 i = 0; i < n; i++, p++) if (*p < x) c++; if (n <= c) c = n - 1; return c; }
