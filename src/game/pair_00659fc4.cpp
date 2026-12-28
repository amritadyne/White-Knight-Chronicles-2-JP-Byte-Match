#include "wkc2.h"
struct S { char p[304]; u64 a:51; bool f:1; u64 b:1; bool g:1; u64 c:10; }; struct G { char p[31393]; u8 f; }; extern "C" G* g_00659fc4_0;
extern "C" {
extern "C" int fn_00659fc4(S* s, bool* r) { if (s->f || s->g || g_00659fc4_0->f) *r = 1; return 1; }
}
