#include "wkc2.h"
extern "C" struct N { char p[32]; N* c[8]; u32 n; }; struct G { u32 z; int a, b; }; extern "C" { extern G g_014a5760; void fn_00bc33c0(void*); void fn_000bc1d8(N* n) { for (int i = 0; i < 8; i++) { N* q = (N*)(i * 4 + (u32)n); N* c = q->c[0]; if (c) { fn_000bc1d8(c); g_014a5760.a--; g_014a5760.b -= 80; fn_00bc33c0(c); q->c[0] = 0; n->n = 0; } } } }
