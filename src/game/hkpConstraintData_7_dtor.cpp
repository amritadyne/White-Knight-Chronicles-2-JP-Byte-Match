#include "wkc2.h"

struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void removeReference() const __asm__("fn_00c922e8");
};
struct dt_00e5b074_b0 : hkReferencedObject {
    virtual ~dt_00e5b074_b0() {}
    virtual void k0();
};
struct dt_00e5b074 : dt_00e5b074_b0 {
    u8 pad[164];
    hkReferencedObject* m_ref;
    virtual ~dt_00e5b074();
};
dt_00e5b074::~dt_00e5b074()
{
    if (m_ref) m_ref->removeReference();
}
