/* The transposed matrix of a rotation, a translation and a scale. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Pose {
    vf4 rotation;
    vm_vec3 translation;
    vm_vec3 scale;
};
extern "C" vm_mat4 fn_00c7e11c(Pose* p) {
    vm_vec3 s = p->scale;
    vm_vec3 t = p->translation;
    vm_mat4 m = vm_scaled(vm_xform(vm_mat3(p->rotation), t), s);
    return vm_transposed(m);
}
