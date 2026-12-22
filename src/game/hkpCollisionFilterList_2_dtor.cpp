#include "wkc2.h"

extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00dd4520_0;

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
            fn_00c8f930(tls_00dd4520_0.f_0, m_data, getCapacity() * sizeof(T), 24);
    }
};
struct hkBool {
    char m_bool;
    hkBool(bool b) { m_bool = b; }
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
    void removeReference() const __asm__("fn_00c922e8");
    void operator delete(void* p) {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_00c8f930(tls_00dd4520_0.f_0, p, b->m_memSizeAndFlags, 40);
    }
};
struct hkpCollidableCollidableFilter {
    virtual ~hkpCollidableCollidableFilter() {}
    virtual bool isCollisionEnabled(const void* a, const void* b) const;   // out of line: the key function
};
struct hkpShapeCollectionFilter {
    virtual ~hkpShapeCollectionFilter() {}
    virtual bool isCollisionEnabled2(const void* a, const void* b, const void* c, int k) const = 0;
    virtual int numShapeKeyHitsLimitBreached(void* in, void* bodyA, void* bodyB, void* bvTree, void* aabb, void* keys, int n) const;
    virtual bool isCollisionEnabled3(const void* a, const void* b, const void* c, const void* d, int ka, int kb) const = 0;
};
struct hkpRayShapeCollectionFilter {
    virtual ~hkpRayShapeCollectionFilter() {}
    virtual bool isCollisionEnabled4(const void* in, const void* s, int k) const;   // out of line: the key function
};
struct hkpRayCollidableFilter {
    virtual ~hkpRayCollidableFilter() {}
    virtual bool isCollisionEnabled5(const void* in, const void* c) const;   // out of line: the key function
};
struct hkpCollisionFilter : hkReferencedObject, hkpCollidableCollidableFilter, hkpShapeCollectionFilter,
                            hkpRayShapeCollectionFilter, hkpRayCollidableFilter {
    u32 m_prepad[2];
    u32 m_type;
    u32 m_postpad[3];
    hkpCollisionFilter();
    virtual ~hkpCollisionFilter() {}
    virtual void init(void* world);
    virtual void p1();
    virtual void p2();
    virtual void p3();
    virtual void p4();
    virtual void p5();
};
struct hkpCollisionFilterList : hkpCollisionFilter {
    hkArray<hkpCollisionFilter*> m_collisionFilters;
    virtual ~hkpCollisionFilterList();
};
hkpCollisionFilterList::~hkpCollisionFilterList()
{
    for (int i = 0; i < m_collisionFilters.getSize(); i++)
        m_collisionFilters[i]->removeReference();
}
