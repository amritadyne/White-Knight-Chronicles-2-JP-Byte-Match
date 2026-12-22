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
struct hkpBvTreeShape : hkpShape {
    u8 m_bvTreeType;
    hkpBvTreeShape(hkFinishLoadedObjectFlag flag) : hkpShape(flag)
    {
        if (flag.m_finishing) { m_type = 8; m_bvTreeType = 2; }
    }
    virtual void queryAabb() const;
};
struct hkpTriSampledHeightFieldBvTreeShape_fin : hkpBvTreeShape {
    hkpSingleShapeContainer m_childContainer;
    hkpTriSampledHeightFieldBvTreeShape_fin(hkFinishLoadedObjectFlag flag) : hkpBvTreeShape(flag), m_childContainer(flag)
    {
        if (flag.m_finishing) { m_bvTreeType = 1; m_type = 8; }
    }
    virtual void own();
};
void finishLoadedObject_00d9e774(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpTriSampledHeightFieldBvTreeShape_fin(f);
}
