#include "wkc2.h"

struct hkFinishLoadedObjectFlag { int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00f01a5c_0;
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
        fn_00c8f930(tls_00f01a5c_0.f_0, p, b->m_memSizeAndFlags, 40);
    }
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
struct hkpConstraintListener {
    virtual ~hkpConstraintListener() {}
    virtual void cl0();
};
struct hkpPairCollisionFilter_00f0225c : hkpCollisionFilter_00d7e618 {
    u32 m_map[4];
    hkpPairCollisionFilter_00f0225c(const hkpCollisionFilter_00d7e618* childFilter);
    ~hkpPairCollisionFilter_00f0225c();
    virtual void pf0();
    virtual void pf1();
    virtual void pf2();
    virtual void pf3();
};
struct hkpConstraintCollisionFilter_00f01488 : hkpPairCollisionFilter_00f0225c, hkpConstraintListener {
    hkpConstraintCollisionFilter_00f01488(const hkpCollisionFilter_00d7e618* childFilter);
    virtual void cf0();   // first: the key function, so the vtable is not emitted here
    virtual ~hkpConstraintCollisionFilter_00f01488();
};
hkpConstraintCollisionFilter_00f01488::~hkpConstraintCollisionFilter_00f01488() {}
// as ._ZN37hkpConstraintCollisionFilter_00f01488D2Ev 00f01488
// as ._ZN37hkpConstraintCollisionFilter_00f01488D1Ev 00f01b18
// as ._ZN37hkpConstraintCollisionFilter_00f01488D0Ev 00f01a5c
// The non-virtual thunks the out-of-line destructor emits.
// as ._ZThn64_N37hkpConstraintCollisionFilter_00f01488D0Ev 00f01a34
// as ._ZThn20_N37hkpConstraintCollisionFilter_00f01488D0Ev 00f01a3c
// as ._ZThn16_N37hkpConstraintCollisionFilter_00f01488D0Ev 00f01a44
// as ._ZThn12_N37hkpConstraintCollisionFilter_00f01488D0Ev 00f01a4c
// as ._ZThn8_N37hkpConstraintCollisionFilter_00f01488D0Ev 00f01a54
// as ._ZThn64_N37hkpConstraintCollisionFilter_00f01488D1Ev 00f01af0
// as ._ZThn20_N37hkpConstraintCollisionFilter_00f01488D1Ev 00f01af8
// as ._ZThn16_N37hkpConstraintCollisionFilter_00f01488D1Ev 00f01b00
// as ._ZThn12_N37hkpConstraintCollisionFilter_00f01488D1Ev 00f01b08
// as ._ZThn8_N37hkpConstraintCollisionFilter_00f01488D1Ev 00f01b10
hkpConstraintCollisionFilter_00f01488::hkpConstraintCollisionFilter_00f01488(const hkpCollisionFilter_00d7e618* childFilter)
    : hkpPairCollisionFilter_00f0225c(childFilter)
{
    m_type = 6;
}
