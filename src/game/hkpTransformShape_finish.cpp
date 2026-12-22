#include "wkc2.h"

struct hkFinishLoadedObjectFlag { int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpShape : hkReferencedObject {
    u32 m_userData;
    int m_type;
    hkpShape(hkFinishLoadedObjectFlag flag) : hkReferencedObject(flag) { if (flag.m_finishing) m_type = 0; }
    virtual void getAabb() const;
};
struct hkpShapeContainer {
    virtual ~hkpShapeContainer() {}
    virtual int getNumChildShapes() const;
};
struct hkpSingleShapeContainer : hkpShapeContainer {
    const hkpShape* m_childShape;
    hkpSingleShapeContainer(hkFinishLoadedObjectFlag) {}
    virtual int getNumChildShapes() const;
};
struct hkpTransformShape : hkpShape {
    hkpSingleShapeContainer m_childShape;
    hkpTransformShape(hkFinishLoadedObjectFlag flag) : hkpShape(flag), m_childShape(flag) { m_type = 15; }
    virtual void castRay() const;
};
void finishLoadedObject_00d9eee8(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpTransformShape(f);
}
