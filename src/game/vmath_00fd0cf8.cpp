/* A body's change of position passed through its inertia and added to its two
   velocities. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Vector {
    vf4 m;
    inline Vector() {}
    inline Vector(vf4 v) : m(v) {}
    inline Vector(const Vector& o) { m = o.m; }
    inline Vector& operator=(const Vector& o) { m = o.m; return *this; }
    inline Vector operator+(const Vector& o) const { return Vector(vec_add(m, o.m)); }
    inline Vector& operator+=(const Vector& o) { *this = *this + o; return *this; }
};
struct Body {
    Vector rows[4];
    Vector a;
    Vector b;
    Vector x;
    Vector y;
    Vector last;
};
static inline void clear_w(Vector& v) { v.m = vec_and(v.m, (vf4)(vu4){0xffffffff, 0xffffffff, 0xffffffff, 0}); }
extern "C" {
void fn_010571d4(Vector* o, const Body& m, const Vector& v);
void fn_00fd0cf8(const Vector& p, Body* m) {
    Vector d(vec_sub(p.m, m->last.m));
    m->last.m = p.m;
    Vector r;
    fn_010571d4(&r, *m, d);
    clear_w(r);
    m->a += r;
    m->b += r;
}
}
