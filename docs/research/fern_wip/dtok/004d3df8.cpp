#include "wkc2_ref.h"

struct M { char p[52]; Res r; };
struct T { char p[48]; M* m; };
extern "C" void fn_004d3df8(T* t, const Res& x) { t->m->r = Res(x); }
// as .fn_004d3df8 004d3df8
