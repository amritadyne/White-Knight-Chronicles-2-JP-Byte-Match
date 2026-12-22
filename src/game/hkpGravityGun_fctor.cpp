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
struct hkpFirstPersonGun : hkReferencedObject {
    u8 m_type;
    const char* m_name;
    u8 m_keyboardKey;
    hkArray<void*> m_listeners;
    hkpFirstPersonGun(hkFinishLoadedObjectFlag f);
    virtual void own();
};
struct hkpGravityGun : hkpFirstPersonGun {
    hkArray<void*> m_grabbedBodies;
    hkpGravityGun(hkFinishLoadedObjectFlag f);
    virtual void own2();
};
hkpGravityGun::hkpGravityGun(hkFinishLoadedObjectFlag f) : hkpFirstPersonGun(f)
{
    if (f.m_finishing) m_type = 3;
}
