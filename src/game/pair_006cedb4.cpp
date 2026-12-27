#include "wkc2.h"
struct H { char z[24]; u32 h; }; struct S { char z[16136]; H h; char z1[0]; bool a, b, c, d; s16 e; char f[128]; }; extern "C" { int fn_00035700(u32); int fn_00035ad4(u32); void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*);
extern "C" void fn_006cedb4(S* s, u16 b, const char* c) { H* h = &s->h; bool r = 0 != fn_00035700(h->h); if (h->h != -1 && r) { fn_00035ad4(h->h); h->h = -1; } char* f = s->f; fn_00bc2f30(f, 0, 128); fn_00bc31f0(f, c);  int v = (s16)b; s->e = (v < 0 ? 0 : -1) & b; s->a = 1; s->d = 0; } }
