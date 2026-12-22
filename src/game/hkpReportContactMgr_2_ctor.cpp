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
};
inline u16 min2(u16 a, u16 b) { return a < b ? a : b; }
struct hkpWorld;
struct hkpRigidBody {
    u8 pad[166];
    u16 m_contactPointCallbackDelay;
};
struct hkpContactMgr : hkReferencedObject {
    int m_type;
    hkpContactMgr(int type) : m_type(type) {}
    virtual void k0();
};
struct hkpDynamicsContactMgr : hkpContactMgr {
    hkpWorld* m_world;
    hkpDynamicsContactMgr(int type, hkpWorld* world) : hkpContactMgr(type) {}
    virtual void k1();
};
struct hkpReportContactMgr : hkpDynamicsContactMgr {
    hkpRigidBody* m_bodyA;
    hkpRigidBody* m_bodyB;
    u16 m_skipNextNprocessCallbacks;
    hkpReportContactMgr(hkpWorld* world, hkpRigidBody* bodyA, hkpRigidBody* bodyB);
    virtual void k2();
};
hkpReportContactMgr::hkpReportContactMgr(hkpWorld* world, hkpRigidBody* bodyA, hkpRigidBody* bodyB)
    : hkpDynamicsContactMgr(1, world)
{
    m_skipNextNprocessCallbacks = min2(bodyA->m_contactPointCallbackDelay, bodyB->m_contactPointCallbackDelay);
    m_world = world;
    m_bodyA = bodyA;
    m_bodyB = bodyB;
}
