/* Havok: a constraint's two points, and the distance between them in the
   world. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Body {
    char pad_0[240];
    hk_mat4 transform;
};
struct Constraint {
    char pad_0[24];
    Body* a;
    Body* b;
    char pad_20[16];
    hk_col point_a;
    hk_col point_b;
    float length;
};
extern "C" void fn_00c8dfb4(hk_col* o, const hk_mat4& t, const hk_col& p);
static inline float length(const hk_col& v) {
    hk_quad r;
    vf4 d = hk_dot3(v.v, v.v);
    r.v = vec_madd(hk_rsqrt(d), d, VF4(0.0f));
    return r.f[0];
}
extern "C" void fn_00f290a4(Constraint* c, const hk_col& p, const hk_col& q) {
    c->point_a = p;
    c->point_b = q;
    hk_col x, y;
    Body* a = c->a;
    Body* b = c->b;
    fn_00c8dfb4(&x, a->transform, p);
    fn_00c8dfb4(&y, b->transform, q);
    hk_col d;
    d.v = vec_sub(x.v, y.v);
    c->length = length(d);
}
