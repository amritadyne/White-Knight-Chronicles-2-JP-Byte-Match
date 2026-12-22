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
struct hkpAction;
struct hkpWorld {
    void detachActionFromEntity(hkpAction* action, hkpEntity* entity) __asm__("fn_010578b4");
    void attachActionToEntity(hkpAction* action, hkpEntity* entity) __asm__("fn_010578c4");
};
struct hkpAction : hkReferencedObject {
    hkpWorld* m_world;
    hkpWorld* getWorld() const { return m_world; }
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
    void setEntityA(hkpEntity* entity);
    void setEntityB(hkpEntity* entity);
};
void hkpBinaryAction::setEntityA(hkpEntity* entity)
{
    entity->addReference();
    if (m_entityA != 0) {
        if (getWorld() != 0) getWorld()->detachActionFromEntity(this, m_entityA);
        m_entityA->removeReference();
        m_entityA = 0;
    }
    m_entityA = entity;
    if (getWorld() != 0) getWorld()->attachActionToEntity(this, entity);
}
void hkpBinaryAction::setEntityB(hkpEntity* entity)
{
    entity->addReference();
    if (m_entityB != 0) {
        if (getWorld() != 0) getWorld()->detachActionFromEntity(this, m_entityB);
        m_entityB->removeReference();
        m_entityB = 0;
    }
    m_entityB = entity;
    if (getWorld() != 0) getWorld()->attachActionToEntity(this, entity);
}
