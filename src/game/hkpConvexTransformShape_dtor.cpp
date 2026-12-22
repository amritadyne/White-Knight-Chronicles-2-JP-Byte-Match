#include "wkc2.h"

extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00d8cd08_0;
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
            fn_00c8f930(tls_00d8cd08_0.f_0, m_data, getCapacity() * sizeof(T), 24);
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
    void removeReference() const __asm__("fn_00c922e8");
};
struct hkVector4 { float v[4]; } __attribute__((aligned(16)));
struct hkpShape : hkReferencedObject {
    u32 m_userData;
    int m_type;
    virtual ~hkpShape() {}
    void operator delete(void* p) {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_00c8f930(tls_00d8cd08_0.f_0, p, b->m_memSizeAndFlags, 40);
    }
    virtual void v0();
    virtual void v1();
    virtual void v2();
    virtual void v3();
    virtual void v4();
    virtual void v5();
    virtual void v6();
    virtual void v7();
    virtual void v8();
    virtual void v9();
    virtual void v10();
    virtual void v11();
};
struct hkpShapeContainer {
    virtual ~hkpShapeContainer() {}
    virtual int getNumChildShapes() const;
};
struct hkpSingleShapeContainer : hkpShapeContainer {
    const hkpShape* m_childShape;
    virtual ~hkpSingleShapeContainer() {
        if (m_childShape) m_childShape->removeReference();
    }
    virtual int getNumChildShapes() const;
};
struct hkpSphereRepShape : hkpShape {
    virtual ~hkpSphereRepShape() {}
    virtual void getCollisionSpheres() const;
};
struct hkpConvexShape : hkpSphereRepShape {
    float m_radius;
    virtual void v0();
};
struct hkpConvexTransformShapeBase : hkpConvexShape {
    hkpSingleShapeContainer m_childShape;
    virtual ~hkpConvexTransformShapeBase() {}
    virtual void v1();
};
struct hkpConvexTransformShape : hkpConvexTransformShapeBase {
    float m_transform[16] __attribute__((aligned(16)));
    virtual ~hkpConvexTransformShape();
};
hkpConvexTransformShape::~hkpConvexTransformShape() {}
