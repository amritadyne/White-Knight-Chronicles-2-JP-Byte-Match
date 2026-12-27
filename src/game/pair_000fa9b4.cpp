#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, u32); struct S { char p[856880]; u16 a[64]; char b[256]; };
extern "C" void fn_000fa9b4(S* s) { for (int i = 0; i < 64; i++) s->a[63 - i] = 0; fn_00bc2f30(s->b, 0, 256); }
