#include "wkc2.h"
#include <altivec.h>
struct hkVector4 {
    vector float m_quad;
    void set(float a, float b, float c, float d)
    {
        union { vector float q; float r[4]; } t;
        t.r[0] = a;
        t.r[1] = b;
        t.r[2] = c;
        t.r[3] = d;
        m_quad = t.q;
    }
};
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
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
};
struct hkpFirstPersonGun : hkReferencedObject {
    u8 m_type;
    const char* m_name;
    u8 m_keyboardKey;
    hkArray<void*> m_listeners;
    hkpFirstPersonGun();
    virtual void own();
};
struct hkpWorld;
struct hkpGravityGun : hkpFirstPersonGun {
    hkArray<void*> m_grabbedBodies;
    int m_maxNumObjectsPicked;
    float m_maxMassOfObjectPicked;
    float m_maxDistOfObjectPicked;
    float m_impulseAppliedWhenObjectNotPicked;
    float m_throwVelocity;
    hkVector4 m_capturedObjectPosition;
    hkVector4 m_capturedObjectsOffset;
    hkpGravityGun();
    virtual void own2();
};
hkpGravityGun::hkpGravityGun()
    : m_maxNumObjectsPicked(10), m_maxMassOfObjectPicked(200.0f), m_maxDistOfObjectPicked(50.0f), m_impulseAppliedWhenObjectNotPicked(100.0f), m_throwVelocity(50.0f)
{
    m_type = 3;
    m_name = "GravityGun";
    m_capturedObjectPosition.set(2.5f, 0.6f, 0.0f, 0.0f);
    m_capturedObjectsOffset.set(0.0f, 1.0f, 0.0f, 0.0f);
}
