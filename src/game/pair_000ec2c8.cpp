#include "wkc2.h"
struct S { u32 z[2]; int t[16]; int n; }; extern "C" { void fn_000e9958(S*, int); void fn_000e98e4(S*); }
extern "C" {
extern "C" int fn_000ec2c8(S* s, int k) { fn_000e9958(s, 0); for (int i = 0; i < s->n; i++) if (s->t[i] == k) return 1; fn_000e98e4(s); return 0; }
}
