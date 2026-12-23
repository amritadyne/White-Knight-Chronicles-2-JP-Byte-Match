#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P_001c3a4c { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P_001c3a4c() { p = 0; } P_001c3a4c(const P_001c3a4c& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P_001c3a4c() { free(); } P_001c3a4c& operator=(const P_001c3a4c& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct T_001c3a4c { char p[14]; u8 off; };
extern "C" void fn_001c3a4c(T_001c3a4c* t) { if (t->off) { P_001c3a4c* p = (P_001c3a4c*)(t->p + t->off); if (p) { *p = P_001c3a4c(); t->off = 0; } } }
// as .fn_001c3a4c 001c3a4c
