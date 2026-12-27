#include "wkc2_ref.h"

extern "C" void fn_000c3668(void*);
extern "C" void* fn_000c54cc(void*, const char*);
struct C_004d9210 { char p[100]; void* m; };
extern C_004d9210* G_c;
extern const char S_n[];
struct T_004d9210 { char p[252]; Res r; };
extern "C" void fn_004d9210(T_004d9210* t) { fn_000c3668(t); t->r = Res(fn_000c54cc(G_c->m, S_n)); }
// as .fn_004d9210 004d9210
