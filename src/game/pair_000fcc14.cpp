#include "wkc2.h"
struct S { char p[859100]; char h[1024]; u32 k; char b[1025]; }; extern "C" { void fn_00bc2f30(void*, int, u32); s64 fn_01059a28(void*, u32*, char*, int*); }
extern "C" {
extern "C" S* fn_000fcc14(S* s, int* n, int k) { if (!s->k) return (S*)(0); u32 t = s->k; fn_00bc2f30(s->b, 0, 1024); s64 r = fn_01059a28(s->h, &t, s->b, n); s->b[*n] = 0; if (r) return (S*)(0); if (k) { fn_00bc2f30(s->h, 0, 512); s->k = 0; } return (S*)(s->b); }
}
