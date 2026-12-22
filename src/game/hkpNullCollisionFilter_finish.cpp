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
struct hkpCollidableCollidableFilter {
    virtual ~hkpCollidableCollidableFilter() {}
    virtual void hkpCollidableCollidableFilter_0();
};
struct hkpShapeCollectionFilter {
    virtual ~hkpShapeCollectionFilter() {}
    virtual void hkpShapeCollectionFilter_0();
    virtual void hkpShapeCollectionFilter_1();
    virtual void hkpShapeCollectionFilter_2();
};
struct hkpRayShapeCollectionFilter {
    virtual ~hkpRayShapeCollectionFilter() {}
    virtual void hkpRayShapeCollectionFilter_0();
};
struct hkpRayCollidableFilter {
    virtual ~hkpRayCollidableFilter() {}
    virtual void hkpRayCollidableFilter_0();
};
struct hkpCollisionFilter_00d7e848 : hkReferencedObject, hkpCollidableCollidableFilter, hkpShapeCollectionFilter, hkpRayShapeCollectionFilter, hkpRayCollidableFilter {
    u32 m_prepad[2];
    int m_type;
    hkpCollisionFilter_00d7e848(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void cf0();
    virtual void cf1();
    virtual void cf2();
    virtual void cf3();
    virtual void cf4();
    virtual void cf5();
};
struct hkpNullCollisionFilter_fin : hkpCollisionFilter_00d7e848 {
    hkpNullCollisionFilter_fin(hkFinishLoadedObjectFlag f) : hkpCollisionFilter_00d7e848(f) { if (f.m_finishing) m_type = 1; }
    virtual void cf0();   // key function: keeps the vtable and destructors out of this file
};
void finishLoadedObject_00d7e848(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpNullCollisionFilter_fin(f);
}
