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
struct hkpShapeContainer {
    virtual ~hkpShapeContainer() {}
    virtual int getNumChildShapes() const;
};
struct hkpConvexPieceShape_d : hkpConvexShape, hkpShapeContainer {
    void* m_displayMesh;
    virtual void kf();
    virtual ~hkpConvexPieceShape_d() {}
    virtual void d0();
    virtual void d1();
    virtual void d2();
    virtual void d3();
    virtual void d4();
    virtual void d5();
    virtual void d6();
    virtual void d7();
    virtual void d8();
    virtual void d9();
    virtual void d10();
    virtual void d11();
    virtual void d12();
    virtual void d13();
    virtual void d14();
};
void destroy_00ddc7bc(hkpConvexPieceShape_d* p)
{
    p->hkpConvexPieceShape_d::~hkpConvexPieceShape_d();
}
