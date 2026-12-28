#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { u32 a0; char z4[8]; u32 a12; u32 a16; u32 a20; u32 a24; char z28[4]; u32 a32; char z36[216]; u32 a252; char z256[216]; u32 a472; };
 
extern "C" {
void* fn_00bc2f30(void*, int, int);

extern "C" void fn_0047005c(S* s) {  s->a32 = 0; fn_00bc2f30((char*)s + 36, 0, 72); fn_00bc2f30((char*)s + 108, 0, 72); fn_00bc2f30((char*)s + 180, 0, 72); s->a252 = 0; fn_00bc2f30((char*)s + 256, 0, 72); fn_00bc2f30((char*)s + 328, 0, 72); fn_00bc2f30((char*)s + 400, 0, 72); s->a472 = 0; fn_00bc2f30((char*)s + 476, 0, 72); fn_00bc2f30((char*)s + 548, 0, 72); fn_00bc2f30((char*)s + 620, 0, 72); s->a0 = 0; s->a12 = 0; s->a16 = 0; s->a20 = 0; s->a24 = 0;  }
}
