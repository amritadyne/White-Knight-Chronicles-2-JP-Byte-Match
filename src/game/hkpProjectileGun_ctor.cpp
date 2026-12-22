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
struct hkpProjectileGun : hkpFirstPersonGun {
    int m_maxProjectiles;
    float m_reloadTime;
    float m_reload;
    hkArray<void*> m_projectiles;
    hkpWorld* m_world;
    hkpWorld* m_destructionWorld;
    hkpProjectileGun(hkpWorld* world, hkpWorld* destructionWorld);
    virtual void own2();
};
hkpProjectileGun::hkpProjectileGun(hkpWorld* world, hkpWorld* destructionWorld) : m_maxProjectiles(5), m_reloadTime(0.3f), m_reload(0.0f), m_world(world), m_destructionWorld(destructionWorld) {}
