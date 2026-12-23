// A node's world matrix: its parent's times its own.
#include "wkc2.h"

extern "C" {
#include "wkc2_vmath.h"
struct P { char p[96]; vm_mat4 m; };
struct T { char p[16]; P* f_10; char q[12]; vm_mat4 a; vm_mat4 b; };
static inline vm_mat4 world(T* t) { if (t->f_10) return t->f_10->m * t->a; return vm_copy(t->a); }
void fn_00b69b78(T* t) { t->b = vm_copy(world(t)); }
}
