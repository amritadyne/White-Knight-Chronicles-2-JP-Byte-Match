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
struct hkpMotion : hkReferencedObject {
    u8 pad[286 - 8];
    s16 m_gravityFactor;
    hkpMotion(hkFinishLoadedObjectFlag flag) : hkReferencedObject(flag) { if (flag.m_finishing) m_gravityFactor = 0x3f80; }
    virtual void k0();
};
struct m_00dfea1c_0 : hkpMotion {
    m_00dfea1c_0(hkFinishLoadedObjectFlag flag) : hkpMotion(flag) {}
    virtual void k1();
};
struct m_00dfea1c_1 : m_00dfea1c_0 {
    m_00dfea1c_1(hkFinishLoadedObjectFlag flag) : m_00dfea1c_0(flag) {}
    virtual void k2();
};
void finishLoadedObject_00dfea1c(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) m_00dfea1c_1(f);
}
struct m_00dfec18_0 : hkpMotion {
    m_00dfec18_0(hkFinishLoadedObjectFlag flag) : hkpMotion(flag) {}
    virtual void k1();
};
void finishLoadedObject_00dfec18(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) m_00dfec18_0(f);
}
