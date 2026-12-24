extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_0105b108(void*); extern "C" int fn_0105b068(void*);
extern char gm[] __asm__("lbl_0155044c");
struct Lk { char* m; Lk(char* a) : m(a) { fn_0105b108(m); } ~Lk() { fn_0105b068(m); } };
struct At { int v; int inc() { fn_0105b108(gm + 8); ++v; fn_0105b068(gm + 8); return v; } int dec() { fn_0105b108(gm + 8); --v; fn_0105b068(gm + 8); return v; } };
struct T { virtual ~T(); At rc; };
void f(T* t) { if (t->rc.dec() == 0) delete t; }
// as ._Z1fP1T 00b2decc
