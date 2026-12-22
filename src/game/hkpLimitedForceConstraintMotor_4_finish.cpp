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
struct fin_00defb90_base : hkReferencedObject {
    fin_00defb90_base(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void k0();
};
struct fin_00defb90_mid : fin_00defb90_base {
    fin_00defb90_mid(hkFinishLoadedObjectFlag f) : fin_00defb90_base(f) {}
    virtual void k1();
};
struct fin_00defb90 : fin_00defb90_mid {
    fin_00defb90(hkFinishLoadedObjectFlag f) : fin_00defb90_mid(f) {}
    virtual void k2();
};
void finishLoadedObject_00defb90(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) fin_00defb90(f);
}
