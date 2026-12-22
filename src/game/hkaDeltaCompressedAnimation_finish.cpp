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
struct hkaAnimation : hkReferencedObject {
    hkaAnimation(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void getNumOriginalFrames() const;
};
struct hkaDeltaCompressedAnimation_fin : hkaAnimation {
    hkaDeltaCompressedAnimation_fin(hkFinishLoadedObjectFlag f) : hkaAnimation(f) { if (f.m_finishing) handleEndian(); }
    void handleEndian() __asm__("fn_00f7ec98");
    virtual void own();
};
void finishLoadedObject_00f5c158(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkaDeltaCompressedAnimation_fin(f);
}
