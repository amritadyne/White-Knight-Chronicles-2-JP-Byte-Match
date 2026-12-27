#include "wkc2.h"
#include "wkc2.h"
struct S { u8 z[8]; u32 a[16]; int n; void set(u32 v) { for (int i = n; i > 0; i--) a[i] = a[i - 1]; a[0] = v; n++;} }; extern "C" { void fn_000e9958(u32, int); void fn_000e98e4(u32); }
extern "C" void fn_000ec720(S* s, u32 v) { fn_000e9958((u32)s, 0); s->set(v); fn_000e98e4((u32)s); }
