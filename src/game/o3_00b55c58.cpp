extern "C" void stub_any();
#include "wkc2.h"
struct T_00b55c58 { int a; u32 h; }; typedef unsigned long long P;
extern "C" int fn_00b78c14(u32, P*, bool*);
u32 f_00b55c58(T_00b55c58* t, bool* o) { P p; bool b; fn_00b78c14(t->h, &p, &b); *o = b; return (u32)p; }
// as ._Z10f_00b55c58P10T_00b55c58Pb 00b55c58
