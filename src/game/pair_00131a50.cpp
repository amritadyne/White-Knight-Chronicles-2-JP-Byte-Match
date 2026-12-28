#include "wkc2.h"
#include "wkc2.h"
struct C64 { char c[64]; }; struct S { char p0[86326]; C64 c; };
extern "C" void fn_00bc2f30(void*, int, u32);
extern "C" void fn_00131a50(S* s, const C64* p) { if (p) __builtin_memcpy(&s->c, p, 64); else fn_00bc2f30(&s->c, 0, 64); }
