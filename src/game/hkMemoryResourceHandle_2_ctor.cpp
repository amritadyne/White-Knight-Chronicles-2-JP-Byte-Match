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
};
template <class T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
    ~hkArray();
};
struct hkResourceBase : hkReferencedObject {
    virtual void k0();
};
struct hkResourceHandle : hkResourceBase {
    virtual void k1();
};
struct hkMemoryResourceHandle : hkResourceHandle {
    struct ExternalLink;
    void* m_object;
    const void* m_class;
    bool m_b16;
    bool m_b17;
    int m_i20;
    hkArray<ExternalLink> m_references;
    hkMemoryResourceHandle();
    virtual void k2();
};
hkMemoryResourceHandle::hkMemoryResourceHandle()
{
    m_object = 0;
    m_class = 0;
    m_i20 = 0;
    m_b17 = false;
    m_b16 = false;
}
