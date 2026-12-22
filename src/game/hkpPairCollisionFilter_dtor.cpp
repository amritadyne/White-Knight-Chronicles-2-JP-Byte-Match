#include "wkc2.h"

struct hkFinishLoadedObjectFlag { int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr_d0 { void* f_0; };
extern __thread tlsr_d0 tls_00f02500_0;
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
    void operator delete(void* p)
    {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_00c8f930(tls_00f02500_0.f_0, p, b->m_memSizeAndFlags, 40);
    }
    void removeReference() const __asm__("fn_00c922e8");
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
    ~hkpCollisionFilter_00d7e618() {}
    virtual void cf0();
    virtual void cf1();
    virtual void cf2();
    virtual void cf3();
    virtual void cf4();
    virtual void cf5();
};
struct hkPointerMap_00f0225c {
    void* m_elem;
    int m_numElems;
    int m_hashMod;
    ~hkPointerMap_00f0225c();
};
struct hkpPairCollisionFilter_00f0225c : hkpCollisionFilter_00d7e618 {
    hkPointerMap_00f0225c m_disabledPairs;
    const hkpCollisionFilter_00d7e618* m_childFilter;
    virtual void cf0();   // key function: keeps the vtable out of this file
    virtual ~hkpPairCollisionFilter_00f0225c();
};
hkpPairCollisionFilter_00f0225c::~hkpPairCollisionFilter_00f0225c()
{
    if (m_childFilter)
    {
        m_childFilter->removeReference();
    }
}
// The D2 and D1 destructors (identical code) as plain functions that run the
// inline destructor, so this file emits no vtable or D0.
