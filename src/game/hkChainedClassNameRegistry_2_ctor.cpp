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
struct hkStringMapBase {
    void* m_elem;
    int m_numElems;
    int m_hashMod;
    int m_pad;
    void construct() __asm__("fn_01056a94");
    hkStringMapBase() { construct(); }
};
struct hkClassNameRegistry : hkReferencedObject {
    virtual const char* getName() const;
};
struct hkDynamicClassNameRegistry : hkClassNameRegistry {
    void* m_8;
    hkStringMapBase m_map;
    hkDynamicClassNameRegistry() : m_8(0) {}
    virtual void k1();
};
struct hkChainedClassNameRegistry : hkDynamicClassNameRegistry {
    const hkClassNameRegistry* m_next;
    hkChainedClassNameRegistry(const hkClassNameRegistry* next);
    virtual void k2();
};
hkChainedClassNameRegistry::hkChainedClassNameRegistry(const hkClassNameRegistry* next)
    : m_next(next)
{
    if (m_next) m_next->addReference();
}
