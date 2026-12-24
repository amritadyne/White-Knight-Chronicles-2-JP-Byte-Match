extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_0105b108(void*); extern "C" int fn_0105b068(void*);
extern char gm[] __asm__("lbl_0155044c");
struct At { volatile int v; int inc() { fn_0105b108(gm + 8); ++v; fn_0105b068(gm + 8); return v; } };
struct T { int v; At rc; };
void f(T* t) { t->rc.inc(); }
// as ._Z1fP1T 00b2df78
