#include "wkc2.h"
struct L { u32 a[192]; u32 n; }; extern "C" { void* fn_00bc2f30(void*, int, u32); void fn_0059b038(void*, L*); } struct S { u32 z[2]; void* h; }; static char pad_00566798[24]; extern "C" void* stub_pad_00566798() { return pad_00566798; } static L l_00566798;
extern "C" {
extern "C" int fn_00566798(S* s, u32* o, u32 i) { L* l = &l_00566798; fn_00bc2f30(l, 0, 772); fn_0059b038(s->h, l); if ((u32)i < l->n) { *o = l->a[(int)i]; return 1; } return 0; }
}
