#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P() { p = 0; } P(const P& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P() { free(); } P& operator=(const P& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct T { char p[14]; u8 off; };
extern "C" void fn_001c3a4c(T* t) { if (t->off) { P* p = (P*)(t->p + t->off); if (p) { *p = P(); t->off = 0; } } }
// as .fn_001c3a4c 001c3a4c
