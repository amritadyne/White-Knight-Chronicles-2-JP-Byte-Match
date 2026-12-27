#include "wkc2.h"
struct H { char z[24]; u32 h; }; struct S { char z[13072]; bool a, b, c, d; s16 e; char f[128]; char z1[1230]; H h; }; extern "C" { int fn_00035700(u32); void fn_00035ad4(u32); void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*);
extern "C" void fn_006cf86c(S* s, int b, const char* c) { H* h = &s->h; bool r = fn_00035700(h->h) != 0; if (h->h != -1 && r) { fn_00035ad4(h->h); h->h = -1; } char* f = s->f; fn_00bc2f30(f, 0, 128); fn_00bc31f0(f, c); s->d = 0; s->e = b; s->a = 1; } }
