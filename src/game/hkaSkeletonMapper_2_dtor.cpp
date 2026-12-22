#include "wkc2.h"

extern "C" void fn_01057194(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00f6f0e0_0;
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    enum { CAPACITY_MASK = 0x3fffffff, DONT_DEALLOCATE_FLAG = 0x80000000 };
    int getCapacity() const { return m_capacityAndFlags & CAPACITY_MASK; }
    ~hkArray() {
        if ((m_capacityAndFlags & DONT_DEALLOCATE_FLAG) == 0)
            fn_01057194(tls_00f6f0e0_0.f_0, m_data, getCapacity() * sizeof(T), 24);
    }
};
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkaSkeleton;
struct hkaSkeletonMapperData {
    struct SimpleMapping { char d[64]; } __attribute__((aligned(16)));
    struct ChainMapping { char d[112]; } __attribute__((aligned(16)));
    hkaSkeleton* m_skeletonA;
    hkaSkeleton* m_skeletonB;
    hkArray<SimpleMapping> m_simpleMappings;
    hkArray<ChainMapping> m_chainMappings;
    hkArray<short> m_unmappedBones;
};
struct hkaSkeletonMapper : hkReferencedObject {
    hkaSkeletonMapperData m_mapping;
    virtual ~hkaSkeletonMapper();
    void operator delete(void* p) {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_01057194(tls_00f6f0e0_0.f_0, p, b->m_memSizeAndFlags, 59);
    }
};
hkaSkeletonMapper::~hkaSkeletonMapper() {}
