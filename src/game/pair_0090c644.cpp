#include "wkc2.h"
struct T { char a[1563]; }; extern "C" void fn_00bc8580(void*, const void*, u32); struct S { char p[36]; T t; };
extern "C" void fn_0090c644(S* s, T t) { fn_00bc8580(&s->t, &t, 1563); }
