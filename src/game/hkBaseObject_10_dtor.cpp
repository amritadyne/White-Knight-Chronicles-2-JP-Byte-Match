#include "wkc2.h"

extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr_d0 { void* f_0; };
extern __thread tlsr_d0 tls_00d9ff68_0;
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    enum { CAPACITY_MASK = 0x3fffffff, DONT_DEALLOCATE_FLAG = 0x80000000 };
    int getCapacity() const { return m_capacityAndFlags & CAPACITY_MASK; }
    ~hkArray() {
        if ((m_capacityAndFlags & DONT_DEALLOCATE_FLAG) == 0)
            fn_00c8f930(tls_00d9ff68_0.f_0, m_data, getCapacity() * sizeof(T), 24);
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
        fn_00c8f930(tls_00d9ff68_0.f_0, p, b->m_memSizeAndFlags, 40);
    }
};
template <typename T> struct hkRefPtr {
    T* m_pntr;
    ~hkRefPtr() { if (m_pntr) m_pntr->removeReference(); m_pntr = 0; }
};
struct hkStruct64_d9ff68 { u8 b[64]; };
struct hkObj_00d9ff68 : hkReferencedObject {
    hkRefPtr<hkReferencedObject> m_ref;
    int m_12;
    hkArray<void*> m_a16;
    hkArray<hkStruct64_d9ff68> m_a28;
    virtual void k0();   // first: the key function, so the vtable is not emitted here
    virtual ~hkObj_00d9ff68();
};
hkObj_00d9ff68::~hkObj_00d9ff68()
{
}
