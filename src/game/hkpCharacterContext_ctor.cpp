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
struct hkpCharacterContext : hkReferencedObject {
    int m_characterType;
    const hkReferencedObject* m_stateManager;
    int m_currentState;
    int m_previousState;
    u8 m_filterEnable;
    float m_maxLinearAcceleration;
    float m_maxLinearVelocity;
    float m_gain;
    hkpCharacterContext(const hkReferencedObject* manager, int initialState);
    virtual void own();
};
hkpCharacterContext::hkpCharacterContext(const hkReferencedObject* manager, int initialState)
    : m_characterType(0), m_stateManager(manager), m_currentState(initialState), m_previousState(initialState),
      m_filterEnable(true)
{
    m_maxLinearVelocity = 20.0f;
    m_maxLinearAcceleration = 625.0f;
    m_gain = 1.0f;
    m_stateManager->addReference();
}
