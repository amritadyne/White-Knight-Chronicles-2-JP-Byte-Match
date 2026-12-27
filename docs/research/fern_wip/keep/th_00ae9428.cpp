#include "wkc2.h"
typedef void* __attribute__((may_alias)) vptr_t;
extern char v0[] __asm__("lbl_v0"), v1[] __asm__("lbl_v1");
#define VP(p, x) *(vptr_t*)(p) = (void*)(x)
extern "C" { void fn_00ae80e8(void*) throw(); void fn_00ae9770(void*); void fn_00bc8190(void*); }
struct Ba { void* v; int x[3]; ~Ba() { VP(this, v0); } };
struct De : Ba { s8 m; ~De() { v = (void*)v1; fn_00ae80e8(this); fn_00ae9770(&m); } };
void f(De* p) { const De& p_r = *p; p_r.~De(); }
// as ._Z1fP2De 00ae9428
