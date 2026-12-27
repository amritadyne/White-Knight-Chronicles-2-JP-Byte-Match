#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
struct Bl; extern "C" { void fn_00b2decc(Bl*); void fn_00b2df78(Bl*); }
struct Rf { Bl* p; void rel() { if (p) { fn_00b2decc(p); p = 0; } } Rf() { p = 0; } Rf(const Rf& o) { p = o.p; if (p) fn_00b2df78(p); } ~Rf() { rel(); } Rf& operator=(const Rf& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct T { Rf r; char b[1024]; int x[17]; int a, c; }; extern "C" { void fn_00bccc80(void*); void fn_00bc80a0(void*, int, u32); }
extern "C" void fn_0096a85c(T* t) { t->c = 0; t->a = 0; fn_00bccc80(t->x); fn_00bc80a0(t->b, 0, 1024); t->r = Rf(); }
