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
    void addReference() const __asm__("fn_00c91ca4");
};
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
};
char* hkString_strDup(const char* s) __asm__("fn_00c87a30");
struct hkResourceBase : hkReferencedObject {
    virtual void rb0();
};
struct hkResourceContainer : hkResourceBase {
    virtual void rc0();
};
struct hkMemoryResourceContainer : hkResourceContainer {
    u8 m_owned;
    char* m_name;
    hkMemoryResourceContainer* m_parent;
    hkArray<void*> m_resourceHandles;
    hkArray<hkMemoryResourceContainer*> m_children;
    hkMemoryResourceContainer(const char* name);
    virtual void own();
};
hkMemoryResourceContainer::hkMemoryResourceContainer(const char* name)
{
    m_name = hkString_strDup(name);
    m_owned = true;
    m_parent = 0;
}
