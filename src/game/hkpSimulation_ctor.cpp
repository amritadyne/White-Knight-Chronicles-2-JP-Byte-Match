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
struct hkpWorld;
struct hkpSimulation : hkReferencedObject {
    void* m_determinismCheckObject;
    hkpWorld* m_world;
    u8 m_lastProcessingStep;
    float m_simulateUntilTime;
    float m_frameMarkerPsiSnap;
    int m_28;
    float m_currentTime;
    float m_currentPsiTime;
    void* m_physicsDeltaTime;
    hkpSimulation(hkpWorld* world);
    virtual void own();
};
hkpSimulation::hkpSimulation(hkpWorld* world)
{
    m_world = world;
    m_simulateUntilTime = 0.0f;
    m_frameMarkerPsiSnap = 0.0f;
    m_currentTime = -1.0f;
    m_currentPsiTime = 0.0001f;
    m_lastProcessingStep = 1;
    m_physicsDeltaTime = 0;
    m_determinismCheckObject = 0;
}
