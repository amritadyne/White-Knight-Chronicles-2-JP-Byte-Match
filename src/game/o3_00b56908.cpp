extern "C" void stub_any();
#include "wkc2.h"
struct T_00b56908 { int a; u32 h; };
extern "C" int fn_00b78e44(u32, int);
void f_00b56908(T_00b56908* t, int x) { if (x == 0) fn_00b78e44(t->h, 0); else if (x == 1) fn_00b78e44(t->h, 1); }
// as ._Z10f_00b56908P10T_00b56908i 00b56908
