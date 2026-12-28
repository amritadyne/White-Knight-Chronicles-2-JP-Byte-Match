#include "wkc2.h"
struct S { int fd; void* b; u32 n, k; }; extern "C" void fn_00bc2ee0(void*, const void*, u32);
extern "C" {
extern "C" int fn_00147f6c(S* s, void* d, u32 n) { int r = -1; if (s->fd != -1 && s->b) { u32 m = s->n > n ? n : s->n; fn_00bc2ee0(s->b, d, m); s->k = m; r = m; } return r; }
}
