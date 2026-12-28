#include "wkc2.h"
struct S { u32 z[2]; char* o; }; struct S1b { char p[264]; void* m; }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; }; extern "C" { extern Gb* g_0040828c_0; extern const char g_0040828c_2[]; void fn_003ea448(void*); u32 fn_000769b4(const char*, const char*, int, int, int, int); u8 fn_003d97d0(void*, u32); void fn_003e8ae8(void*, u32, u8, int, int); } static const char* const tb[] = {"itm98_002001", ""};
extern "C" {
extern "C" void fn_0040828c(S* s) { void* m = g_0040828c_0->o->s->m; char* o = s->o + 180; if (!o) return; fn_003ea448(o); for (u8 i = 0; *tb[i]; i++) { u32 k = fn_000769b4(g_0040828c_2, tb[i], 0, -1, 0, 0); fn_003e8ae8(o, k, fn_003d97d0(m, k), 0, 0); } }
}
