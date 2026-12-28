#include "wkc2.h"
extern "C" struct S { char p[16]; u32 end, b, c, d; char* m; }; extern "C" void fn_00bc2f30(void*, int, u32); extern "C" { void fn_0002db70(S* s, int r) { char* m = s->m; u32 n = s->b + s->c; if (m) { fn_00bc2f30(s->m, 0, n); s->d = 0; s->b = 0; if (r) while (s->end != n) { S* q = (S*)(n + s->m); if (q) { n += q->end + 48; fn_0002db70(q, 1); } } s->c = n; } } }
