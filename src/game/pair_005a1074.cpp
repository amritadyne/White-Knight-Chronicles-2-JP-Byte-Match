#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" float fn_005a2b20(float);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct S { u8 b; char p[21]; u16 h; };
extern "C" int fn_005a1074(S** p, int x) { S* s = *p; if (s->b) return 0; return (int)((float)x * fn_005a2b20((float)(s16)s->h)); }
