/* A plane: its point and corner, the normal from its rotation, and what is
   computed from them. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Vector {
    vf4 m;
};
struct Plane {
    Vector point;
    Vector corner;
    Vector normal;
    char pad_30[80];
    Vector squares;
    Vector length;
};
extern "C" {
static __attribute__((noinline)) Vector stub_000bc0e0(vf4 v) { Vector r; __asm__ volatile ("" : "=v"(r.m) : "v"(v)); return r; }
static __attribute__((noinline)) void stub_000bc164(Plane* a, vf4 v) { __asm__ volatile ("" : : "r"(a), "v"(v)); }
void fn_000bcd60(Plane* a, const Vector* p, const Vector* q, vf4 u, vf4 v) {
    a->point = *p;
    a->corner = *q;
    a->normal = stub_000bc0e0(u);
    a->squares.m = vec_madd(a->normal.m, a->normal.m, VF4(-0.0f));
    a->length.m = vec_splat(dot3(a->corner.m, a->corner.m), 0);
    stub_000bc164(a, v);
}
}
