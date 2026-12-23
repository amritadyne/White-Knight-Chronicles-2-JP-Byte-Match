#include "wkc2_ref.h"

extern "C" void* fn_00bc4800(void*, const char*);
struct T_000c54cc { char p[24]; void* h; };
extern "C" void* fn_000c54cc(T_000c54cc* t, const char* s) { Res r(t->h); return fn_00bc4800(r.p, s); }
// as .fn_000c54cc 000c54cc
