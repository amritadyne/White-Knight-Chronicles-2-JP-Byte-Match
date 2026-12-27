/* A node's matrix from its scale, rotation and translation, in its parent's
   frame when it has one. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Node {
    char pad_0[48];
    vm_vec3 scale;
    vf4 rotation;
    vm_vec3 translation;
    vm_mat4 world;
};
extern "C" void fn_00b15848(Node* n, Node* parent) {
    vm_vec3 s = n->scale;
    vm_vec3 t = n->translation;
    vm_mat4 m = vm_scaled(vm_xform(vm_mat3(n->rotation), t), s);
    if (parent) {
        n->world = parent->world * m;
    } else {
        n->world = m;
    }
}
