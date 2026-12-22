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
struct hkRefTarget { void fn() __asm__("fn_00c91500"); };
struct hk_00ca2288 : hkReferencedObject {
    hkRefTarget* m_obj;
    hk_00ca2288(hkRefTarget* obj);
    virtual void own();
};
hk_00ca2288::hk_00ca2288(hkRefTarget* obj) : m_obj(obj) { if (m_obj) obj->fn(); }
