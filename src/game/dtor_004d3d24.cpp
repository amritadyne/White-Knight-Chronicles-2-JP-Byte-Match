#include "wkc2_ref.h"

struct M_004d3d24 { char p[56]; Res r; };
struct T_004d3d24 { char p[48]; M_004d3d24* m; };
extern "C" void fn_004d3d24(T_004d3d24* t, const Res& x) { t->m->r = Res(x); }
// as .fn_004d3d24 004d3d24
