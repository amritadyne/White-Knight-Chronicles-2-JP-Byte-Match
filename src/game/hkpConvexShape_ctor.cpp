#include "wkc2.h"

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
    void addReference() const __asm__("fn_00c91ca4");
};
struct hkpShape : hkReferencedObject {
    u32 m_userData;
    int m_type;
    hkpShape(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape() {}
    virtual void getAabb() const;
};
struct hkpShapeContainer {
    virtual ~hkpShapeContainer() {}
    virtual int getNumChildShapes() const;
};
struct hkpSingleShapeContainer : hkpShapeContainer {
    const hkpShape* m_childShape;
    hkpSingleShapeContainer(const hkpShape* s) : m_childShape(s) { m_childShape->addReference(); }
    hkpSingleShapeContainer(const hkpShape* s, int ref) : m_childShape(s) { if (ref == 1) m_childShape->addReference(); }
    virtual int getNumChildShapes() const;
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
struct hkpConvexTransformShapeBase : hkpConvexShape {
    hkpSingleShapeContainer m_childShape;
    hkpConvexTransformShapeBase(int type, float radius, const hkpConvexShape* childShape, int ref);
    virtual void getAabb() const;
};
hkpConvexTransformShapeBase::hkpConvexTransformShapeBase(int type, float radius, const hkpConvexShape* childShape, int ref)
    : hkpConvexShape(type, radius), m_childShape(childShape, ref)
{
}
