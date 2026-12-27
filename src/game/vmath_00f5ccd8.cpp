/* The mean of an array of vectors. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Vector {
    vf4 m;
};
struct Vectors {
    Vector* data;
    int size;
};
static inline void add(Vector& v, const Vector& o) { v.m = vec_add(v.m, o.m); }
static inline void scale(Vector& v, float f) { v.m = vec_madd(v.m, hk_splat(f), VF4(0.0f)); }
extern "C" {
Vector fn_00f5ccd8(const Vectors& a) {
    Vector r;
    r.m = VF4(0.0f);
    int n = a.size;
    if (n > 0) {
        Vector* p = a.data;
        for (int i = 0; i < n; i++) {
            add(r, p[i]);
        }
    }
    scale(r, 1.0f / (float)n);
    return r;
}
}
