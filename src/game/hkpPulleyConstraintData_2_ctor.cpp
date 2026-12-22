#include "wkc2.h"

#include <altivec.h>
typedef vector float hkQuadReal;
struct hkVector4 {
    hkQuadReal m_quad;
    void operator=(const hkVector4& v) { m_quad = v.m_quad; }
    void setAdd4(const hkVector4& a, const hkVector4& b) { m_quad = vec_add(a.m_quad, b.m_quad); }
    void setSub4(const hkVector4& a, const hkVector4& b) { m_quad = vec_sub(a.m_quad, b.m_quad); }
    void setMul4(const hkVector4& a, const hkVector4& b) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, b.m_quad, z); }
    void setZero4() { const hkQuadReal z = {0, 0, 0, 0}; m_quad = z; }
    void setAll(float a)
    {
        union { hkQuadReal q; float r[4]; } t;
        t.r[0] = a;
        m_quad = vec_splat(t.q, 0);
    }
    float dot3(const hkVector4& v) const
    {
        const hkQuadReal z = {0, 0, 0, 0};
        hkQuadReal x = vec_madd(m_quad, v.m_quad, z);
        union { hkQuadReal q; float r[4]; } t;
        t.q = vec_add(vec_add(x, vec_sld(x, x, 8)), vec_sld(x, x, 4));
        return t.r[0];
    }
    void mul4(const hkVector4& a) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, m_quad, z); }
    float& operator()(int i) { return ((float*)&m_quad)[i]; }
};
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpShape : hkReferencedObject {
    u32 m_userData;
    int m_type;
    hkpShape(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape() {}
    virtual void getAabb() const;
};
struct hkpSphereRepShape : hkpShape {
    hkpSphereRepShape(int type) : hkpShape(type) {}
    virtual void getCollisionSpheres() const;
};
struct hkpConvexShape : hkpSphereRepShape {
    float m_radius;
    hkpConvexShape(int type, float radius) : hkpSphereRepShape(type) { m_radius = radius; }
    virtual void getSupportingVertex() const;
};
template <class T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
    ~hkArray();
};
struct hkpConstraintAtom {
    u16 m_type;
    hkpConstraintAtom(int type) : m_type(type) {}
};
struct hkpSetLocalTranslationsConstraintAtom : hkpConstraintAtom {
    hkVector4 m_translationA __attribute__((aligned(16)));
    hkVector4 m_translationB;
    hkpSetLocalTranslationsConstraintAtom() : hkpConstraintAtom(3) {}
};
struct hkpPulleyConstraintAtom : hkpConstraintAtom {
    hkVector4 m_fixedPivotAinWorld __attribute__((aligned(16)));
    hkVector4 m_fixedPivotBinWorld;
    float m_ropeLength;
    float m_leverageOnBodyB;
    hkpPulleyConstraintAtom() : hkpConstraintAtom(20) {}
};
struct hkpConstraintData : hkReferencedObject {
    u32 m_userData;
    hkpConstraintData() : m_userData(0) {}
    virtual void k0();
};
struct hkpPulleyConstraintData : hkpConstraintData {
    struct Atoms {
        hkpSetLocalTranslationsConstraintAtom m_translations;
        hkpPulleyConstraintAtom m_pulley;
    } __attribute__((aligned(16)));
    Atoms m_atoms;
    hkpPulleyConstraintData();
    virtual void k1();
};
hkpPulleyConstraintData::hkpPulleyConstraintData()
{
    m_atoms.m_translations.m_translationA.setZero4();
    m_atoms.m_translations.m_translationB.setZero4();
    m_atoms.m_pulley.m_fixedPivotAinWorld.setZero4();
    m_atoms.m_pulley.m_fixedPivotBinWorld.setZero4();
    m_atoms.m_pulley.m_ropeLength = 0.0f;
    m_atoms.m_pulley.m_leverageOnBodyB = 1.0f;
}
