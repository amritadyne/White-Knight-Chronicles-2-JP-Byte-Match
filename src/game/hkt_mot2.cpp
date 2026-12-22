#include "wkc2.h"
typedef __vector float hkQuadReal;
struct hkVector4 { hkQuadReal m_quad;
    void setMul4(float r, const hkVector4& v) { hkVector4 t; t.setAll(r); const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(v.m_quad, t.m_quad, z); }
    void addMul4(hkQuadReal r, const hkVector4& v) { m_quad = vec_madd(v.m_quad, r, m_quad); }
    void setAll(float a) { union { hkQuadReal q; float r[4]; } t; t.r[0] = a; m_quad = vec_splat(t.q, 0); }
};
struct M_00dfd6fc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21();  virtual void applyLin(const hkVector4& imp); };
extern "C" void fn_00dfd6fc(M_00dfd6fc* self, float dt, const hkVector4& f)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->applyLin(imp);
}
struct M_00dfde74 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21();  virtual void applyLin(const hkVector4& imp); };
extern "C" void fn_00dfde74(M_00dfde74* self, float dt, const hkVector4& f)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->applyLin(imp);
}
struct M_00dfed44 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21();  virtual void applyLin(const hkVector4& imp); };
extern "C" void fn_00dfed44(M_00dfed44* self, float dt, const hkVector4& f)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->applyLin(imp);
}
