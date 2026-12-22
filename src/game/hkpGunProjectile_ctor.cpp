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
struct hkpContactListener {
    virtual ~hkpContactListener() {}
    virtual void cl0();
};
struct hkpFirstPersonGun;
struct hkpRigidBody;
struct hkpGunProjectile : hkReferencedObject, hkpContactListener {
    u8 m_flags;
    hkReferencedObject* m_body;
    float m_existanceTime;
    hkpFirstPersonGun* m_gun;
    hkpGunProjectile(hkpFirstPersonGun* gun, hkReferencedObject* body);
    virtual void g0();
    virtual void g1();
    virtual void g2();
    virtual void g3();
    virtual void g4();
    virtual void own();
};
hkpGunProjectile::hkpGunProjectile(hkpFirstPersonGun* gun, hkReferencedObject* body)
    : m_flags(0), m_body(body), m_existanceTime(0), m_gun(gun)
{
    m_body->addReference();
}
