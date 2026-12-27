#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00bc37a0(void*);
extern "C" void fn_00bc3740(void*);
struct Res { void* p; Res() { p = 0; } Res(void* q) { p = q; if (p) fn_00bc37a0(p); } Res(const Res& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Res() { free(); } Res& operator=(const Res& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct T_004d4768 { char p[44]; Res r; void set(void* h); };
void T_004d4768::set(void* h) { r = Res(h); }
// as ._ZN10T_004d47683setEPv 004d4768
