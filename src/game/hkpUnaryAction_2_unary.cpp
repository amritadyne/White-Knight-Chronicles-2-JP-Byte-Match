#include "wkc2.h"

extern "C" void fn_010572f4(void* array, int elemSize);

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
struct hkpSimulationIsland;
struct hkpAction;
struct hkpWorld {
    void detachActionFromEntity(hkpAction* action, hkpEntity* entity) __asm__("fn_010578b4");
    void attachActionToEntity(hkpAction* action, hkpEntity* entity) __asm__("fn_010578c4");
};
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    enum { CAPACITY_MASK = 0x3fffffff };
    void pushBack(const T& t) {
        if (m_size == (m_capacityAndFlags & CAPACITY_MASK)) fn_010572f4(this, sizeof(T));
        m_data[m_size++] = t;
    }
};
struct hkpAction : hkReferencedObject {
    hkpWorld* m_world;
    hkpWorld* getWorld() const { return m_world; }
    hkpSimulationIsland* m_island;
    u32 m_userData;
    const char* m_name;
    hkpAction(u32 userData) : m_world(0), m_island(0), m_userData(userData), m_name(0) {}
    virtual ~hkpAction() {}
    virtual void entityRemovedCallback(hkpEntity* entity);
};
struct hkpUnaryAction : hkpAction {
    hkpEntity* m_entity;
    hkpUnaryAction(hkpEntity* body = 0, u32 userData = 0);
    virtual ~hkpUnaryAction();
    void getEntities(hkArray<hkpEntity*>& entitiesOut);
    void setEntity(hkpEntity* entity);
};
void hkpUnaryAction::getEntities(hkArray<hkpEntity*>& entitiesOut)
{
    entitiesOut.pushBack(m_entity);
}
hkpUnaryAction::hkpUnaryAction(hkpEntity* body, u32 userData)
    : hkpAction(userData), m_entity(body)
{
    if (m_entity != 0) m_entity->addReference();
}
void hkpUnaryAction::setEntity(hkpEntity* entity)
{
    if (m_entity != 0) {
        if (getWorld() != 0) getWorld()->detachActionFromEntity(this, m_entity);
        m_entity->removeReference();
        m_entity = 0;
    }
    m_entity = entity;
    m_entity->addReference();
    if (getWorld() != 0) getWorld()->attachActionToEntity(this, m_entity);
}
hkpUnaryAction::~hkpUnaryAction()
{
    if (m_entity != 0) { m_entity->removeReference(); m_entity = 0; }
}
