#include "wkc2.h"
extern "C" { u8 fn_006abce0(void*); struct S { char p[31872]; void* h; char q[8384]; u8 a; char r[7]; int b; }; int fn_006ee134(S* s, u8* o) { if (fn_006abce0(s->h) || s->a || s->b) *o = 1; return 1; } }
