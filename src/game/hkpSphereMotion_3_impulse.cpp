// By hand: fn_00dfef28, an impulse applied at a point (linear velocity += imp
// * invMass, angular velocity += invInertia * cross(p - centre of mass, imp)).
// Written with an hkVector4-like class: the cross product's permute masks
// read inline (as locals GCC loads them in another order), the inverse
// inertia through a const accessor (see HANDOFF, motion impulse).
#include "wkc2.h"
struct im_00dfef28_c { vec f_0; };
extern "C" { extern const im_00dfef28_c g_00dfef28_0; extern const im_00dfef28_c g_00dfef28_1; }
struct im_00dfef28_v {
    vec v;
    void addMul4(const im_00dfef28_v& a, const im_00dfef28_v& b) { v = vec_madd(a.v, b.v, v); }
    void addMul4(const im_00dfef28_v& a, vec b) { v = vec_madd(a.v, b, v); }
    void setSub4(const im_00dfef28_v& a, const im_00dfef28_v& b) { v = vec_sub(a.v, b.v); }
    void setCross(const im_00dfef28_v& a, const im_00dfef28_v& b) {
        vec t = vec_madd(vec_perm(a.v, a.v, (vector unsigned char)g_00dfef28_1.f_0), vec_perm(b.v, b.v, (vector unsigned char)g_00dfef28_0.f_0), (vector float){0, 0, 0, 0});
        v = vec_nmsub(vec_perm(a.v, a.v, (vector unsigned char)g_00dfef28_0.f_0), vec_perm(b.v, b.v, (vector unsigned char)g_00dfef28_1.f_0), t);
    }
    static vec getW(const im_00dfef28_v& x) { return vec_splat(x.v, 3); }
};
struct im_00dfef28_m {
    char pad_0[96];
    im_00dfef28_v m_centerOfMass;
    char pad_70[80];
    im_00dfef28_v m_inertiaAndMassInv;
    im_00dfef28_v m_linearVelocity;
    im_00dfef28_v m_angularVelocity;
    const im_00dfef28_v& getInv() const { return m_inertiaAndMassInv; }
};
extern "C" void fn_00dfef28(im_00dfef28_m* m, const im_00dfef28_v* imp, const im_00dfef28_v* p) {
    m->m_linearVelocity.addMul4(*imp, im_00dfef28_v::getW(m->getInv()));
    im_00dfef28_v r; r.setSub4(*p, m->m_centerOfMass);
    im_00dfef28_v c; c.setCross(r, *imp);
    m->m_angularVelocity.addMul4(m->getInv(), c);
}
