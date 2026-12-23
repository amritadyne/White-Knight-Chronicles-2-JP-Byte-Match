extern "C" void stub_any();
#include "wkc2.h"
struct T { int a; u32 h; }; typedef unsigned long long P;
extern "C" int fn_00b78c14(u32, P*, bool*);
u32 f(T* t, bool* o) { P p; bool b; fn_00b78c14(t->h, &p, &b); *o = b; return (u32)p; }
// as ._Z1fP1TPb 00b55c58
