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
struct fin_00defcc8_base : hkReferencedObject {
    fin_00defcc8_base(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void k0();
};
struct fin_00defcc8_mid : fin_00defcc8_base {
    fin_00defcc8_mid(hkFinishLoadedObjectFlag f) : fin_00defcc8_base(f) {}
    virtual void k1();
};
struct fin_00defcc8 : fin_00defcc8_mid {
    fin_00defcc8(hkFinishLoadedObjectFlag f) : fin_00defcc8_mid(f) {}
    virtual void k2();
};
void finishLoadedObject_00defcc8(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) fin_00defcc8(f);
}
