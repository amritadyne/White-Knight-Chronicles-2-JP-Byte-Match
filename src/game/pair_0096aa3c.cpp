#include "wkc2.h"
struct S { u32 z[3]; u32 k; };
extern "C" {
extern "C" void fn_0096aa3c(S* s) { u32 k = s->k + 16; if (k > 0x2fffffe) k = 0x2000000; s->k = k < 0x2000000 ? 0x2000000 : k; }
}
