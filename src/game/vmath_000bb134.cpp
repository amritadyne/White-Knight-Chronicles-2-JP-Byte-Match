/* A matrix from a translation, a rotation and a scale in another library's
   types, converted one by one. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Quat {
    vf4 m;
    inline Quat() {}
};
struct Raw {
    vf4 m;
    inline Raw() {}
    inline Raw(const Raw& o) { m = o.m; }
};
struct Pose {
    Raw translation, rotation, scale;
};
extern "C" {
static __attribute__((noinline)) vm_vec3 stub_000ba014(const Raw& v) { vm_vec3 r; __asm__ volatile ("" : "=v"(r.m) : "r"(&v)); return r; }
static __attribute__((noinline)) Quat stub_000ba088(const Raw& v) { Quat r; __asm__ volatile ("" : "=v"(r.m) : "r"(&v)); return r; }
}
static inline vm_vec3 vector(Raw v) { return stub_000ba014(v); }
static inline Quat quaternion(Raw v) { return stub_000ba088(v); }
extern "C" vm_mat4 fn_000bb134(const Pose* p) {
    Quat q = quaternion(p->rotation);
    vm_vec3 t = vector(p->translation);
    vm_mat4 m;
    m = vm_xform(vm_mat3(q.m), t);
    vm_vec3 s = vector(p->scale);
    m = vm_scaled(m, s);
    return m;
}
