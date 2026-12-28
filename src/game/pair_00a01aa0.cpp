#include "wkc2.h"
struct S { char* p; int n, k; }; extern "C" void fn_00bc8580(void*, const void*, u32);
extern "C" {
extern "C" int fn_00a01aa0(u32 s_, void* d, int m) { S* s = (S*)s_; if (!s_) return 0; int r = s->n - s->k; if (r <= 0) return 0; if (r > m) r = m; fn_00bc8580(d, s->p + s->k, r); s->k += r; return r; }
}
