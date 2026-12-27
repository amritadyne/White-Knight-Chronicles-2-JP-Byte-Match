#include "wkc2_ref.h"

extern "C" void* fn_00bc3790(u32, u32);
struct U_004ce1ec { char p[72]; Res r; };
struct T_004ce1ec { char p[3288]; u32 h; };
extern "C" void fn_004ce1ec(T_004ce1ec* t, U_004ce1ec* u, u32 k) { u->r = Res(fn_00bc3790(t->h, k)); }
// as .fn_004ce1ec 004ce1ec
