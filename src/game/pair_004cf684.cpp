#include "wkc2.h"
struct F4 { u32 t[3]; u32 w; }; struct S { u32 z[2]; F4 a; F4 b; char p[24]; u32 on; char q[70]; u8 k; }; extern "C" void fn_000c39b0(S*);
extern "C" {
extern "C" void fn_004cf684(S* s) { s->a = s->b; if (s->on && *(float*)&s->a.w > 0.0f && s->k) fn_000c39b0(s); }
}
