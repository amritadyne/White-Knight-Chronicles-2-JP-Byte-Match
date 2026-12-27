extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_0105b108(void*); extern "C" int fn_0105b068(void*);
extern char gm[] __asm__("lbl_0155044c");
struct At_00b2df78 { volatile int v; int inc() { fn_0105b108(gm + 8); ++v; fn_0105b068(gm + 8); return v; } };
struct T_00b2df78 { int v; At_00b2df78 rc; };
void f_00b2df78(T_00b2df78* t) { t->rc.inc(); }
// as ._Z10f_00b2df78P10T_00b2df78 00b2df78
