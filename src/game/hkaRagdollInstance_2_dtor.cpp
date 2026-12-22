#include "wkc2.h"

extern "C" void fn_01057194(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00fc6b90_0;
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    enum { CAPACITY_MASK = 0x3fffffff, DONT_DEALLOCATE_FLAG = 0x80000000 };
    int getSize() const { return m_size; }
    int getCapacity() const { return m_capacityAndFlags & CAPACITY_MASK; }
    T& operator[](int i) { return m_data[i]; }
    ~hkArray() {
        if ((m_capacityAndFlags & DONT_DEALLOCATE_FLAG) == 0)
            fn_01057194(tls_00fc6b90_0.f_0, m_data, getCapacity() * sizeof(T), 24);
    }
};
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void removeReference() const __asm__("fn_01057224");
};
struct hkpRigidBody : hkReferencedObject {};
struct hkpConstraintInstance : hkReferencedObject {};
struct hkaSkeleton;
struct hkaRagdollInstance : hkReferencedObject {
    hkArray<hkpRigidBody*> m_rigidBodies;
    hkArray<hkpConstraintInstance*> m_constraints;
    hkArray<int> m_boneToRigidBodyMap;
    const hkaSkeleton* m_skeleton;
    virtual ~hkaRagdollInstance();
    void operator delete(void* p) {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_01057194(tls_00fc6b90_0.f_0, p, b->m_memSizeAndFlags, 14);
    }
};
hkaRagdollInstance::~hkaRagdollInstance()
{
    for (int i = 0; i < m_rigidBodies.getSize(); i++)
        m_rigidBodies[i]->removeReference();
    for (int c = 0; c < m_constraints.getSize(); c++)
        m_constraints[c]->removeReference();
}
