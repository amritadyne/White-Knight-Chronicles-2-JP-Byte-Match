/* A point held inside a rectangle on the ground (x and z). */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Point {
    vf4 m;
    inline vf4 x() const { return vec_splat(m, 0); }
    inline vf4 z() const { return vec_splat(m, 2); }
    inline void x(vf4 v) { m = vm_set_x(m, v); }
    inline void z(vf4 v) { m = vm_set_z(m, v); }
};
struct Area {
    char pad_0[4544];
    Point low;
    char pad_11d0[32];
    Point high;
};
static inline vu4 not_above(vf4 a, vf4 b) {
    vu4 m = (vu4)vec_cmpgt(a, b);
    return vec_nor(m, m);
}
static inline bool holds(vu4 m) { return vec_all_gt(m, (vu4)VF4(0.0f)); }
extern "C" void fn_00819838(Area* a, Point* p) {
    if (holds(not_above(p->x(), a->low.x()))) p->x(a->low.x());
    if (holds(not_above(a->high.x(), p->x()))) p->x(a->high.x());
    if (holds(not_above(p->z(), a->low.z()))) p->z(a->low.z());
    if (holds(not_above(a->high.z(), p->z()))) p->z(a->high.z());
}
