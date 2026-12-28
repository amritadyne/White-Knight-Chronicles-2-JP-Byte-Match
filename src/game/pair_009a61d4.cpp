#include "wkc2.h"
extern "C" void fn_009aaa64(void*); struct H { u32 a, b, c; }; struct S { char p[20656]; char a[4]; char b[160]; int id; u32 c; void* d; void cl() { fn_009aaa64(a); } }; extern "C" { H fn_00bc8a30(int); void fn_01056904(H, void*, u32); void fn_00bcd3c0(void*); }
extern "C" {
extern "C" void fn_009a61d4(S* s) { if (!s->d) { fn_01056904(fn_00bc8a30(s->id), s->d, s->c); fn_00bcd3c0(s->b); s->d = 0; s->c = 0; } s->cl(); }
}
