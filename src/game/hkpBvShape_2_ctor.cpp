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
struct hkpBvShape : hkpShape {
    const hkpShape* m_boundingVolumeShape;
    hkpSingleShapeContainer m_childShape;
    hkpBvShape(const hkpShape* boundingVolumeShape, const hkpShape* childShape);
    virtual void getAabb() const;
};
hkpBvShape::hkpBvShape(const hkpShape* boundingVolumeShape, const hkpShape* childShape)
    : hkpShape(27), m_boundingVolumeShape(boundingVolumeShape), m_childShape(childShape)
{
    m_boundingVolumeShape->addReference();
}
