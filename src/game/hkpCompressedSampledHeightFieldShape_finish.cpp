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
struct hkpShape : hkReferencedObject {
    u32 m_userData;
    int m_type;
    hkpShape(hkFinishLoadedObjectFlag flag) : hkReferencedObject(flag) { if (flag.m_finishing) m_type = 0; }
    virtual void getAabb() const;
};
struct hkpHeightFieldShape : hkpShape {
    hkpHeightFieldShape(hkFinishLoadedObjectFlag flag) : hkpShape(flag) { m_type = 25; }
    virtual void collideSpheres() const;
};
struct hkpSampledHeightFieldShape : hkpHeightFieldShape {
    u8 pad_[13];
    bool m_b29;
    hkpSampledHeightFieldShape(hkFinishLoadedObjectFlag flag) : hkpHeightFieldShape(flag) { if (flag.m_finishing) m_type = 13; }
    virtual void getHeightAtImpl() const;
};
struct hkpCompressedSampledHeightFieldShape_fin : hkpSampledHeightFieldShape {
    hkpCompressedSampledHeightFieldShape_fin(hkFinishLoadedObjectFlag flag) : hkpSampledHeightFieldShape(flag) { if (flag.m_finishing) m_b29 = 1; }
    virtual void own();
};
void finishLoadedObject_00d97404(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpCompressedSampledHeightFieldShape_fin(f);
}
