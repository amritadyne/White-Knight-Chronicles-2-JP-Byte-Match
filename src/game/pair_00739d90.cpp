#include "wkc2.h"
struct S { char z[36]; void* w; char z1[310]; char a[128], b[128]; s16 h, k; }; extern "C" { void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*); char* fn_006ae564(void*, s16); char* fn_006ae550(void*, s16); }
extern "C" void fn_00739d90(S* s) { fn_00bc2f30(s->a, 0, 128); fn_00bc2f30(s->b, 0, 128); s16 h = s->h; s16 k = s->k; if (h == -1) h = 0; if (k == -1) k = 0; fn_00bc31f0(s->a, fn_006ae564(s->w, h)); fn_00bc31f0(s->b, fn_006ae550(s->w, k)); }
