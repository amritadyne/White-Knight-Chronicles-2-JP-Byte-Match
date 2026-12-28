#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct EE { char* a; u32 b; bool c; bool d; }; struct S { char z0[304]; char* a304; u32 a308; EE e[8]; };
 
extern "C" {
char* fn_000ea390(int, int, int);

extern "C" int fn_000e76d8(S* s) { s->a304 = fn_000ea390(256, 4194304, 1); s->a308 = 4194304; for (int i = 0; i < 8; i++) { s->e[i].a = s->a304 + i * 524288; s->e[i].b = 524288; s->e[i].c = 0; s->e[i].d = 0; } return 0; }
}
