#include "wkc2.h"
struct S { S() {} u32 f0; float f4, f8, f12, f16, f20, f24, f28; int a : 6, b : 1, c : 1, k : 24; s16 f36, f38, f40; };
extern "C" void fn_002217ac(S* s) { s->f4 = 12.0f; s->f8 = 16.0f; s->f12 = 1.91986215f; s->a = 1; s->f0 = 0; s->b = 0; s->f28 = 0; s->c = 0; s->f38 = 0; s->f40 = 0; *(s16*)((char*)s + 34) = -1; s->f24 = 0; s->f36 = -1; s->f20 = 0; s->f16 = 0;}
