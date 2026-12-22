#include "wkc2.h"

typedef float hkQuadReal __attribute__((vector_size(16)));
struct hkVector4 {
    hkQuadReal m_quad;
    void operator=(const hkVector4& v) { m_quad = v.m_quad; }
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
struct hkpCapsuleShape : hkpConvexShape {
    hkVector4 m_vertexA;
    hkVector4 m_vertexB;
    hkpCapsuleShape(const hkVector4& vertexA, const hkVector4& vertexB, float radius);
    virtual void getAabb() const;
};
hkpCapsuleShape::hkpCapsuleShape(const hkVector4& vertexA, const hkVector4& vertexB, float radius)
    : hkpConvexShape(5, radius)
{
    m_vertexA = vertexA;
    m_vertexB = vertexB;
    m_vertexA(3) = radius;
    m_vertexB(3) = radius;
}
