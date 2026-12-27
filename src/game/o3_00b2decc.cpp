extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_0105b108(void*); extern "C" int fn_0105b068(void*);
extern char gm[] __asm__("lbl_0155044c");
struct Lk_00b2decc { char* m; Lk_00b2decc(char* a) : m(a) { fn_0105b108(m); } ~Lk_00b2decc() { fn_0105b068(m); } };
struct At_00b2decc { int v; int inc() { fn_0105b108(gm + 8); ++v; fn_0105b068(gm + 8); return v; } int dec() { fn_0105b108(gm + 8); --v; fn_0105b068(gm + 8); return v; } };
struct T_00b2decc { virtual ~T_00b2decc(); At_00b2decc rc; };
void f_00b2decc(T_00b2decc* t) { if (t->rc.dec() == 0) delete t; }
// as ._Z10f_00b2deccP10T_00b2decc 00b2decc
