extern "C" void stub_any();
#include "wkc2.h"
struct M_00ac8b04 { u64 z[5]; };
struct T_00ac8b04 { u32 z[4]; M_00ac8b04 m; T_00ac8b04* nx; T_00ac8b04* d; u32 z4; void* p; };
extern "C" bool fn_00c5eb48(T_00ac8b04*);
extern "C" void fn_00adfe40(M_00ac8b04*);
extern "C" void fn_00adfd88(M_00ac8b04*);
void* f_00ac8b04(T_00ac8b04*); extern "C" { static void* stub_self(T_00ac8b04*) __attribute__((alias("_Z10f_00ac8b04P10T_00ac8b04"))); }
void* f_00ac8b04(T_00ac8b04* t) { fn_00c5eb48(t); fn_00adfe40(&t->m); void* r = t->p; if (r == 0) { T_00ac8b04* d = t->d; if (d) { fn_00adfd88(&t->m); return stub_self(d); } } fn_00adfd88(&t->m); return r; }
// as ._Z10f_00ac8b04P10T_00ac8b04 00ac8b04
