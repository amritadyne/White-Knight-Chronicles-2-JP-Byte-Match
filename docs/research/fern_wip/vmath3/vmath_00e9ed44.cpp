/* Havok: a contact point copied, its normal chosen by the shape's kind. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Shape {
    int f_0;
    char pad_4[12];
    int f_10;
    char pad_14[76];
    hk_col f_60;
    char pad_70[112];
    hk_col f_e0;
    char pad_f0[128];
    hk_col f_170;
};
struct Contact {
    hk_col point;
    hk_col normal;
    float distance;
};
static inline void add_scaled(hk_col* o, const hk_col& a, const hk_col& b, const hk_col& s) {
    o->v = vec_madd(b.v, vec_splat(s.v, 3), a.v);
}
extern "C" void fn_00e9ed44(Shape* a0, Contact* a1, Contact* a2) {
    a2->distance = ((float*)a1)[3];
    a2->point = a1->point;
    if (a0->f_0 == 1) {
        (&a2->point)[1].v = a0->f_60.v;
    } else if (a0->f_10 == 1) {
        add_scaled(&(&a2->point)[1], a0->f_e0, a2->point, a1->point);
    } else {
        (&a2->point)[1].v = a0->f_170.v;
    }
}
