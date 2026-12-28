#include "wkc2.h"
struct S { char p[10168]; void* a; int b, c; u32 z; int d; bool e; }; extern "C" bool fn_0082a01c(void*, u32, int);
extern "C" {
extern "C" int fn_008f7b28(S* s, u8 k) {  int r = 0; if (s->a) { u8 q = fn_0082a01c(s->a, (u32)(s->b), 0); s->a = 0; if (k) { s->c = 4; s->d = 0; } else { s->c = k; s->d = k; s->b = k; } s->e = 0; r = q != 0; } return r;  }
}
