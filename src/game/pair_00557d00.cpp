#include "wkc2.h"
struct C4 { u16 a[20]; u16 b; }; struct S { u32 z; void* o; short k; }; extern "C" C4* fn_00570cec(void*, void*);
extern "C" {
extern "C" void fn_00557d00(S* s, C4* r) { *r = *fn_00570cec(s->o, (void*)(int)s->k); }
}
