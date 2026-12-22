#include "wkc2.h"

#include <altivec.h>
typedef vector float hkQuadReal;
struct hkVector4 {
    hkQuadReal m_quad;
    void operator=(const hkVector4& v) { m_quad = v.m_quad; }
    void setAdd4(const hkVector4& a, const hkVector4& b) { m_quad = vec_add(a.m_quad, b.m_quad); }
    void setSub4(const hkVector4& a, const hkVector4& b) { m_quad = vec_sub(a.m_quad, b.m_quad); }
    void setMul4(const hkVector4& a, const hkVector4& b) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, b.m_quad, z); }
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
struct hkAabb { hkVector4 m_min; hkVector4 m_max; };
extern hkQuadReal hkQuadReal0_5;
struct hkpHeightFieldShape : hkpShape {
    hkpHeightFieldShape(int type) : hkpShape(type) {}
    virtual void collideSpheres() const;
};
struct hkpPlaneShape : hkpHeightFieldShape {
    hkVector4 m_plane;
    hkVector4 m_aabbCenter;
    hkVector4 m_aabbHalfExtents;
    hkpPlaneShape(const hkVector4& plane, const hkAabb& aabb);
    hkpPlaneShape(const hkVector4& direction, const hkVector4& center, const hkVector4& halfExtents);
    virtual void getAabb() const;
};
hkpPlaneShape::hkpPlaneShape(const hkVector4& plane, const hkAabb& aabb)
    : hkpHeightFieldShape(28)
{
    m_plane = plane;
    const hkQuadReal z = {0, 0, 0, 0};
    m_aabbCenter.m_quad = vec_madd(hkQuadReal0_5, vec_add(aabb.m_min.m_quad, aabb.m_max.m_quad), z);
    m_aabbHalfExtents.m_quad = vec_madd(hkQuadReal0_5, vec_sub(aabb.m_max.m_quad, aabb.m_min.m_quad), z);
}
hkpPlaneShape::hkpPlaneShape(const hkVector4& direction, const hkVector4& center, const hkVector4& halfExtents)
    : hkpHeightFieldShape(28)
{
    m_plane = direction;
    m_plane(3) = -direction.dot3(center);
    m_aabbCenter = center;
    m_aabbHalfExtents = halfExtents;
}
