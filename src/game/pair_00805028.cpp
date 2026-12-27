#include "wkc2.h"
struct R { char c[512]; }; struct S { char p[36]; R r[21]; }; extern "C" void fn_00bc31f0(void*, void*); extern "C" void fn_00bc2f30(void*, int, int); 
extern "C" int fn_00805028(S* s) { for (int i = 20; i != 0; i--) fn_00bc31f0(&s->r[i], &s->r[i - 1]); fn_00bc2f30(&s->r[0], 0, 128); return 1; }
