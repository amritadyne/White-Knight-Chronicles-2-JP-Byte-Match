#include "wkc2.h"
#include "wkc2_vmath.h"
struct N { char p[24]; vm_mat4* m; }; struct S { char p[36]; N* n; }; vm_mat4 f_0009c8b4(S* s) { return vm_copy(*s->n->m); }
