#include "wkc2_ref.h"

struct M_004d3df8 { char p[52]; Res r; };
struct T_004d3df8 { char p[48]; M_004d3df8* m; };
extern "C" void fn_004d3df8(T_004d3df8* t, const Res& x) { t->m->r = Res(x); }
// as .fn_004d3df8 004d3df8
