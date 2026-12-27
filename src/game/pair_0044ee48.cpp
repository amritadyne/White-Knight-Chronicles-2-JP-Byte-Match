#include "wkc2.h"
struct S { char z[920]; u16 n; const char* nm[48]; u32 h[48]; }; extern "C" { extern char g_011aff30[]; u32 fn_000769b4(void*, const char*, int, int, int, int); }
extern "C" int fn_0044ee48(S* s, const char* nm) { if (!nm) return s->n; if (s->n >= 48) return s->n; u32 h = fn_000769b4(g_011aff30, nm, 0, -1, 0, 0); int n = s->n; const char** q = s->nm; u32* p = s->h; for (u32 i = 0; i < n; i++, q++, p++) if (*p == h) return n; *q = nm; *p = h; s->n++; return s->n; }
