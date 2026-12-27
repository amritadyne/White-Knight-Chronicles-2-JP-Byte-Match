#include "wkc2.h"
typedef bool FLT;
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[1780]; u32 a1780; u32 a1784; u8 a1788; FLT a1789; char z1790[10]; u8 a1800; u8 a1801; char z1802[2]; u32 a1804; u32 a1808; };
 
extern "C" {
int fn_000e63dc(S*, S*); int fn_000e6464(void*, S*); int fn_000e7060(void*, S*); int fn_000e70b4(void*, S*); int fn_000ea678(void*, S*); int fn_000ea6a4(void*, S*); int fn_000ea998(void*, S*); int fn_000e3cf4(void*, S*); int fn_000e3f1c(void*, S*); int fn_000e3f4c(void*, S*); int fn_000e6454(S*); int fn_000e6488(void*); int fn_000e76d8(void*); int fn_000e70d4(void*); int fn_000ea690(void*); int fn_000edf50(void*); int fn_000ed9b4(void*); int fn_000e3d0c(void*); int fn_000e3f3c(void*); int fn_000e3f88(void*);

extern "C" int fn_000e3428(S* s) { u8 v0; if (s->a1789 == 0) { v0 = u8(s->a1789); s->a1789 = 1; s->a1780 = v0; s->a1784 = v0; s->a1788 = v0; fn_000e63dc(s, s); fn_000e6464((char*)s + 80, s); fn_000e7060((char*)s + 128, s); fn_000e70b4((char*)s + 560, s); fn_000ea678((char*)s + 624, s); fn_000ea6a4((char*)s + 688, s); fn_000ea998((char*)s + 1032, s); fn_000e3cf4((char*)s + 1168, s); fn_000e3f1c((char*)s + 1288, s); fn_000e3f4c((char*)s + 1408, s); fn_000e6454(s); fn_000e6488((char*)s + 80); fn_000e76d8((char*)s + 128); fn_000e70d4((char*)s + 560); fn_000ea690((char*)s + 624); fn_000edf50((char*)s + 688); fn_000ed9b4((char*)s + 1032); fn_000e3d0c((char*)s + 1168); fn_000e3f3c((char*)s + 1288); fn_000e3f88((char*)s + 1408); *(float*)&s->a1804 = 0.0f; *(float*)&s->a1808 = 0.0f; s->a1801 = v0; s->a1800 = v0; } return 1; }
}
