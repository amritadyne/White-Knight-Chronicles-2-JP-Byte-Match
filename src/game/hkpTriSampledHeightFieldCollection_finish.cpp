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
struct hkpShapeCollection : hkpShape, hkpShapeContainer {
    bool m_disableWelding;
    u8 m_collectionType;
    hkpShapeCollection(hkFinishLoadedObjectFlag flag) : hkpShape(flag)
    {
        if (flag.m_finishing) { m_type = 7; m_collectionType = 3; }
    }
    virtual void d0();
    virtual void d1();
    virtual void d2();
    virtual void d3();
    virtual void d4();
    virtual void d5();
    virtual void d6();
    virtual void d7();
};
struct hkpTriSampledHeightFieldCollection_fin : hkpShapeCollection {
    hkpTriSampledHeightFieldCollection_fin(hkFinishLoadedObjectFlag flag) : hkpShapeCollection(flag)
    {
        if (flag.m_finishing) { m_collectionType = 2; m_type = 7; }
    }
    virtual void e0();
    virtual void e1();
    virtual void e2();
    virtual void e3();
};
void finishLoadedObject_00d9e7dc(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpTriSampledHeightFieldCollection_fin(f);
}
