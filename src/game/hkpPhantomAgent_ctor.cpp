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
struct hkpShape : hkReferencedObject {
    u32 m_userData;
    int m_type;
    hkpShape(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape() {}
    virtual void getAabb() const;
};
struct hkpCollidable;
struct hkpCdBody {
    const hkpShape* m_shape;
    u32 m_shapeKey;
    const void* m_motion;
    const hkpCdBody* m_parent;
    const hkpShape* getShape() const { return m_shape; }
    const hkpCollidable* getRootCollidable() const
    {
        const hkpCdBody* body = this;
        while (body->m_parent)
            body = body->m_parent;
        return reinterpret_cast<const hkpCollidable*>(body);
    }
};
struct hkpContactMgr;
struct hkpCollisionAgent : hkReferencedObject {
    hkpContactMgr* m_contactMgr;
    hkpCollisionAgent(hkpContactMgr* mgr) : m_contactMgr(mgr) {}
    virtual void k0();
};
struct hkpPhantomAgent : hkpCollisionAgent {
    const hkpCollidable* m_collidableA;
    const hkpCollidable* m_collidableB;
    void* m_bvPhantomA;
    void* m_bvPhantomB;
    int m_shapeTypeA;
    int m_shapeTypeB;
    hkpPhantomAgent(const hkpCdBody& bodyA, const hkpCdBody& bodyB, hkpContactMgr* mgr);
    virtual void k1();
};
hkpPhantomAgent::hkpPhantomAgent(const hkpCdBody& bodyA, const hkpCdBody& bodyB, hkpContactMgr* mgr)
    : hkpCollisionAgent(mgr)
{
    m_collidableA = bodyA.getRootCollidable();
    m_collidableB = bodyB.getRootCollidable();
    m_shapeTypeA = bodyA.getShape()->m_type;
    m_shapeTypeB = bodyB.getShape()->m_type;
}
