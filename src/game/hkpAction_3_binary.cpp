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
    void addReference() const __asm__("fn_01057274");
    void removeReference() const __asm__("fn_01057224");
};
struct hkpEntity : hkReferencedObject {};
struct hkpAction : hkReferencedObject {
    void* m_world;
    void* m_island;
    u32 m_userData;
    const char* m_name;
    hkpAction(u32 userData) : m_world(0), m_island(0), m_userData(userData), m_name(0) {}
    virtual ~hkpAction() {}
    virtual void entityRemovedCallback(hkpEntity* entity);
};
struct hkpBinaryAction : hkpAction {
    hkpEntity* m_entityA;
    hkpEntity* m_entityB;
    hkpBinaryAction(hkpEntity* a, hkpEntity* b, u32 userData = 0);
    virtual ~hkpBinaryAction();
};
hkpBinaryAction::hkpBinaryAction(hkpEntity* a, hkpEntity* b, u32 userData)
    : hkpAction(userData), m_entityA(a), m_entityB(b)
{
    if (a != 0 || b != 0) {
        if (m_entityA != 0) m_entityA->addReference();
        if (m_entityB != 0) m_entityB->addReference();
    }
}
hkpBinaryAction::~hkpBinaryAction()
{
    if (m_entityA != 0) { m_entityA->removeReference(); m_entityA = 0; }
    if (m_entityB != 0) { m_entityB->removeReference(); m_entityB = 0; }
}
