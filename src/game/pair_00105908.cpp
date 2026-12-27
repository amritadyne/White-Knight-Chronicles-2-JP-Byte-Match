#include "wkc2.h"
struct T { char p[2012]; u32 a : 21, b10 : 1, z9 : 1, b8 : 1, z : 6, b1 : 1, b0 : 1; }; struct S { char p[856012]; u32 q; };
extern "C" void fn_00105908(S* s, int on) { u32 q = s->q; if (!q) return; T* t = (T*)(q + 21216); if (!t) return; if (!on) t->b10 = 0; else t->b10 = 1; }
