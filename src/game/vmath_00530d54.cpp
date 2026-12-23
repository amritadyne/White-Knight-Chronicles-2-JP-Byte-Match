/* An object's position raised by its height, and the mean of an array of
   vectors: structs of one vector returned by value. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Vector {
    vf4 m;
};
struct Unit {
    char pad_0[208];
    Vector position;
    char pad_e0[108];
    float height;
};
extern "C" {
static __attribute__((noinline)) Unit* stub_0052f954(void* p) { Unit* r; __asm__ volatile ("" : "=r"(r) : "r"(p)); return r; }
Vector fn_00530d54(void* a) {
    Vector o;
    vf4 r = stub_0052f954(a)->position.m;
    r = vm_set_y(r, vec_add(vec_splat(r, 1), vsplat(stub_0052f954(a)->height)));
    o.m = r;
    return o;
}
}
