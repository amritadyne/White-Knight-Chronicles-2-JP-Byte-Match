#include "wkc2.h"

extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr_d0 { void* f_0; };
extern __thread tlsr_d0 tls_00de4884_0;
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    enum { CAPACITY_MASK = 0x3fffffff, DONT_DEALLOCATE_FLAG = 0x80000000 };
    int getCapacity() const { return m_capacityAndFlags & CAPACITY_MASK; }
    ~hkArray() {
        if ((m_capacityAndFlags & DONT_DEALLOCATE_FLAG) == 0)
            fn_00c8f930(tls_00de4884_0.f_0, m_data, getCapacity() * sizeof(T), 24);
    }
};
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
    void removeReference() const __asm__("fn_00c922e8");
    void operator delete(void* p)
    {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_00c8f930(tls_00de4884_0.f_0, p, b->m_memSizeAndFlags, 40);
    }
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
struct hkpShapeCollection_d : hkpShape, hkpShapeContainer {
    bool m_disableWelding;
    u8 m_collectionType;
    hkpShapeCollection_d(int type, int collectionType);
    virtual void d0();
    virtual void d1();
    virtual void d2();
    virtual void d3();
    virtual void d4();
    virtual void d5();
    virtual void d6();
    virtual void d7();
    virtual ~hkpShapeCollection_d() {}
};
struct hkpSampledHeightFieldShape;
struct hkpTriSampledHeightFieldCollection : hkpShapeCollection_d {
    const hkReferencedObject* m_heightfield;
    int m_childSize;
    float m_radius;
    hkArray<u16> m_weldingInfo;
    virtual void d0();   // first: the key function, so the vtable is not emitted here
    virtual void t0();
    virtual void t1();
    virtual void t2();
    virtual void t3();
    virtual ~hkpTriSampledHeightFieldCollection();
};
hkpTriSampledHeightFieldCollection::~hkpTriSampledHeightFieldCollection()
{
    m_heightfield->removeReference();
}
