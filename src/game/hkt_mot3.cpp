#include "wkc2.h"
typedef __vector float hkQuadReal;
struct hkVector4 { hkQuadReal m_quad;
    void setMul4(float r, const hkVector4& v) { hkVector4 t; t.setAll(r); const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(v.m_quad, t.m_quad, z); }
    void addMul4(hkQuadReal r, const hkVector4& v) { m_quad = vec_madd(v.m_quad, r, m_quad); }
    void setAll(float a) { union { hkQuadReal q; float r[4]; } t; t.r[0] = a; m_quad = vec_splat(t.q, 0); }
};
struct M_00dfd764 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20();  virtual void applyLin(const hkVector4& imp, const hkVector4& p); };
extern "C" void fn_00dfd764(M_00dfd764* self, float dt, const hkVector4& f, const hkVector4& p)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->applyLin(imp, p);
}
struct M_00dfdd9c { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20();  virtual void applyLin(const hkVector4& imp, const hkVector4& p); };
extern "C" void fn_00dfdd9c(M_00dfdd9c* self, float dt, const hkVector4& f, const hkVector4& p)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->applyLin(imp, p);
}
struct M_00dfedac { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20();  virtual void applyLin(const hkVector4& imp, const hkVector4& p); };
extern "C" void fn_00dfedac(M_00dfedac* self, float dt, const hkVector4& f, const hkVector4& p)
{
    hkVector4 imp; imp.setMul4(dt, f);
    self->applyLin(imp, p);
}
