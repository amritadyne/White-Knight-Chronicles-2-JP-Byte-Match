#include "wkc2_ref.h"

struct M { char p[56]; Res r; };
struct T { char p[48]; M* m; };
extern "C" void fn_004d3d24(T* t, const Res& x) { t->m->r = Res(x); }
// as .fn_004d3d24 004d3d24
