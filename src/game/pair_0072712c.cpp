#include "wkc2.h"
struct S { char p0[36]; void* p; char q[1306]; u8 a, b; char r[8]; u8 c, d; u8 isA() { return a; } u8 isB() { return b; } u8 isC() { return c; } u8 isD() { return d; } bool ab() { if (a) return true; if (b) return true; return false; } bool cd() { if (c) return true; if (d) return true; return false; } }; extern "C" u8 fn_006abce0(void*);
extern "C" int fn_0072712c(S* s, u8* o) { if (s->isA() || s->isB() || s->isC() || s->isD()) *o = 1; if (fn_006abce0(s->p)) *o = 1; return 1; }
