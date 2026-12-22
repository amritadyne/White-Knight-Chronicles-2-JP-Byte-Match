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
template <typename T> struct hkSmallArray {
    T* m_data;
    u16 m_size;
    u16 m_capacityAndFlags;
    void init() { m_capacityAndFlags = 0x8000; m_size = 0; m_data = 0; }
};
struct hkpConstraintInstance : hkReferencedObject {
    void* m_owner;
    void* m_data;
    void* m_constraintModifiers;
    void* m_entities[2];
    u8 m_priority;
    u8 m_wantRuntime;
    u8 m_onDestructionRemapInfo;
    hkSmallArray<void*> m_listeners;
    const char* m_name;
    u32 m_userData;
    void* m_internal;
    u32 m_uid;
    hkpConstraintInstance(int priority);
    virtual void own();
};
hkpConstraintInstance::hkpConstraintInstance(int priority)
{
    m_priority = priority;
    m_wantRuntime = true;
    m_owner = 0;
    m_constraintModifiers = 0;
    m_onDestructionRemapInfo = 0;
    hkSmallArray<void*>* l = &m_listeners;
    l->init();
    m_name = 0;
    m_userData = 0;
    m_internal = 0;
    m_uid = 0xfffffff0;
}
