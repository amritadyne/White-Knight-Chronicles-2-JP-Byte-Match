#include "wkc2.h"
struct S { char p[48]; u32 v; char q[620]; union { u16 id; char id__[2]; }; }; extern "C" u32 fn_004367d0(u16);
extern "C" {
extern "C" void fn_003a7c2c(S* s, u32 a) { u32 m = fn_004367d0(s->id); s->v = m > a ? a : m; }
}
