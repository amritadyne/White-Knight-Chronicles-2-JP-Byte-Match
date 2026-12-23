#include "wkc2.h"
typedef __vector float hkQuadReal;
struct hkVector4 { hkQuadReal m_quad;
    void setMul4(float r, const hkVector4& v) { hkVector4 t; t.setAll(r); const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(v.m_quad, t.m_quad, z); }
    void addMul4(hkQuadReal r, const hkVector4& v) { m_quad = vec_madd(v.m_quad, r, m_quad); }
    void setAll(float a) { union { hkQuadReal q; float r[4]; } t; t.r[0] = a; m_quad = vec_splat(t.q, 0); }
};
struct M_00dfd524 { char pad[192]; hkVector4 m_inv; hkVector4 m_linVel; };
extern "C" void fn_00dfd524(M_00dfd524* self, float dt, const hkVector4& f)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->m_linVel.addMul4(vec_splat(self->m_inv.m_quad, 3), imp);
}
struct M_00dfde34 { char pad[192]; hkVector4 m_inv; hkVector4 m_linVel; };
extern "C" void fn_00dfde34(M_00dfde34* self, float dt, const hkVector4& f)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->m_linVel.addMul4(vec_splat(self->m_inv.m_quad, 3), imp);
}
struct M_00dfec64 { char pad[192]; hkVector4 m_inv; hkVector4 m_linVel; };
extern "C" void fn_00dfec64(M_00dfec64* self, float dt, const hkVector4& f)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->m_linVel.addMul4(vec_splat(self->m_inv.m_quad, 3), imp);
}
