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
struct hkpMoppModifier {
    virtual ~hkpMoppModifier() {}
    virtual void ifn();
};
struct hkpRemoveTerminalsMoppModifier : hkReferencedObject, hkpMoppModifier {
    hkpRemoveTerminalsMoppModifier(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void d0();
    virtual void d1();
};
void finishLoadedObject_00d89ea0(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpRemoveTerminalsMoppModifier(f);
}
