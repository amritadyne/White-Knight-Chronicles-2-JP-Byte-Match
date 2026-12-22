#include "wkc2.h"
#include <altivec.h>
struct hkVector4 {
    vector float m_quad;
    void setZero4() { const vector float z = {0, 0, 0, 0}; m_quad = z; }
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
struct hkpEntity;
struct hkpAction : hkReferencedObject {
    void* m_world;
    void* m_island;
    u32 m_userData;
    const char* m_name;
    virtual void a0();
};
struct hkpBinaryAction : hkpAction {
    hkpEntity* m_entityA;
    hkpEntity* m_entityB;
    hkpBinaryAction(hkpEntity* a, hkpEntity* b, u32 userData);
    virtual void b0();
};
extern const vector float hkQuadReal0001;
struct hkQuaternion {
    hkVector4 m_vec;
    void setIdentity() { m_vec.m_quad = hkQuadReal0001; }
};
struct hkpAngularDashpotAction : hkpBinaryAction {
    hkQuaternion m_rotation;
    float m_strength;
    float m_damping;
    hkpAngularDashpotAction(hkpEntity* a, hkpEntity* b, u32 userData);
    virtual void own();
};
hkpAngularDashpotAction::hkpAngularDashpotAction(hkpEntity* a, hkpEntity* b, u32 userData)
    : hkpBinaryAction(a, b, userData)
{
    m_strength = 0.1f;
    m_damping = 0.01f;
    m_rotation.setIdentity();
}
