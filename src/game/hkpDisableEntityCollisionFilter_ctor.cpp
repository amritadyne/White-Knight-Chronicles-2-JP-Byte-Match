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
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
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
struct hkpCollisionFilter_00d7e618 : hkReferencedObject, hkpCollidableCollidableFilter, hkpShapeCollectionFilter, hkpRayShapeCollectionFilter, hkpRayCollidableFilter {
    u32 m_prepad[2];
    int m_type;
    u32 m_pad36[3];
    hkpCollisionFilter_00d7e618(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    hkpCollisionFilter_00d7e618();
    virtual void cf0();
    virtual void cf1();
    virtual void cf2();
    virtual void cf3();
    virtual void cf4();
    virtual void cf5();
};
struct hkpEntityListener {
    virtual ~hkpEntityListener() {}
    virtual void el0();
};
struct hkpEntity;
struct hkpDisableEntityCollisionFilter : hkpCollisionFilter_00d7e618, hkpEntityListener {
    hkArray<hkpEntity*> m_disabledEntities;
    hkpDisableEntityCollisionFilter();
    virtual void cf0();
    virtual void de0();
    virtual void de1();
};
hkpDisableEntityCollisionFilter::hkpDisableEntityCollisionFilter()
{
}
