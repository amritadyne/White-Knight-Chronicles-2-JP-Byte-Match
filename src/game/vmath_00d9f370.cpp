/* The bounding box of a set of points. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Aabb {
    hk_col lo;
    hk_col hi;
};
#define ONLY_W (vu4)(vf4)(vu4){0, 0, 0, 0xffffffff}
static inline void set_all(hk_col& c, float f) { c.v = hk_splat(f); }
extern "C" {
void fn_00d9f370(const hk_col* p, int n, Aabb* o) {
    if (n == 0) {
        set_all(o->lo, 3.40282e+38f);
        set_all(o->hi, -3.40282e+38f);
        return;
    }
    vf4 lo = p[0].v;
    vf4 hi = lo;
    for (int i = 1; i < n; i++) {
        vf4 x = p[i].v;
        lo = vec_min(lo, x);
        hi = vec_max(hi, x);
    }
    o->lo.v = vec_sel(lo, VF4(0.0f), ONLY_W);
    o->hi.v = vec_sel(hi, VF4(0.0f), ONLY_W);
}
}
