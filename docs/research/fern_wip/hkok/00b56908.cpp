extern "C" void stub_any();
#include "wkc2.h"
struct T { int a; u32 h; };
extern "C" int fn_00b78e44(u32, int);
void f(T* t, int x) { if (x == 0) fn_00b78e44(t->h, 0); else if (x == 1) fn_00b78e44(t->h, 1); }
// as ._Z1fP1Ti 00b56908
