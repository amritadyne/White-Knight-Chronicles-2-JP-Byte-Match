#include "wkc2.h"
struct P { u8 a; int b; }; extern "C" void fn_00807720(void*, P); struct S { char p[4336]; void* q; };
extern "C" void fn_00802a18(S* s, P p) { P q; q.a = p.a; q.b = p.b; fn_00807720(s->q, q); }
