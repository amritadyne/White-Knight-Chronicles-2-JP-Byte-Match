#include "wkc2.h"

#include <altivec.h>
typedef vector float hkQuadReal;
struct hkVector4 {
    hkQuadReal m_quad;
    void operator=(const hkVector4& v) { m_quad = v.m_quad; }
    void setAdd4(const hkVector4& a, const hkVector4& b) { m_quad = vec_add(a.m_quad, b.m_quad); }
    void setSub4(const hkVector4& a, const hkVector4& b) { m_quad = vec_sub(a.m_quad, b.m_quad); }
    void setMul4(const hkVector4& a, const hkVector4& b) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, b.m_quad, z); }
    void setZero4() { const hkQuadReal z = {0, 0, 0, 0}; m_quad = z; }
    void setAll(float a)
    {
        union { hkQuadReal q; float r[4]; } t;
        t.r[0] = a;
        m_quad = vec_splat(t.q, 0);
    }
    float dot3(const hkVector4& v) const
    {
        const hkQuadReal z = {0, 0, 0, 0};
        hkQuadReal x = vec_madd(m_quad, v.m_quad, z);
        union { hkQuadReal q; float r[4]; } t;
        t.q = vec_add(vec_add(x, vec_sld(x, x, 8)), vec_sld(x, x, 4));
        return t.r[0];
    }
    void mul4(const hkVector4& a) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, m_quad, z); }
    float& operator()(int i) { return ((float*)&m_quad)[i]; }
};
extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr_d0 { void* f_0; };
extern __thread tlsr_d0 tls_00d89b4c_0;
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
    void operator delete(void* p)
    {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_00c8f930(tls_00d89b4c_0.f_0, p, b->m_memSizeAndFlags, 40);
    }
    void addReference() const __asm__("fn_00c91ca4");
    void removeReference() const __asm__("fn_00c922e8");
};
struct hkpShape : hkReferencedObject {
    u32 m_userData;
    int m_type;
    hkpShape(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape() {}
    virtual void getAabb() const;
};
struct hkpShapeContainer {
    virtual ~hkpShapeContainer() {}
    virtual int getNumChildShapes() const;
};
struct hkpSingleShapeContainer : hkpShapeContainer {
    const hkpShape* m_childShape;
    hkpSingleShapeContainer(const hkpShape* s) : m_childShape(s) { m_childShape->addReference(); }
    hkpSingleShapeContainer(const hkpShape* s, int ref) : m_childShape(s) { if (ref == 1) m_childShape->addReference(); }
    ~hkpSingleShapeContainer() { if (m_childShape) m_childShape->removeReference(); }
    virtual int getNumChildShapes() const;
};
struct hkRotation {
    hkVector4 m_col0;
    hkVector4 m_col1;
    hkVector4 m_col2;
};
struct hkTransform {
    hkRotation m_rotation;
    hkVector4 m_translation;
    const hkRotation& getRotation() const { return m_rotation; }
};
struct hkQuaternion {
    hkVector4 m_vec;
    void set(const hkRotation& r) __asm__("fn_00c8ac04");
};
template <class T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    T* begin() const { return m_data; }
    int getSize() const { return m_size; }
};
struct hkpMoppCode : hkReferencedObject {
    struct CodeInfo { hkVector4 m_offset; };
    CodeInfo m_info __attribute__((aligned(16)));
    hkArray<u8> m_data;
    int getCodeSize() const { return m_data.getSize(); }
};
struct hkpShapeCollection;
struct hkpBvTreeShape : hkpShape {
    u8 m_bvTreeType;
    hkpBvTreeShape(int type, int bvTreeType) : hkpShape(type), m_bvTreeType(bvTreeType) {}
    virtual void queryAabb() const;
};
struct hkpMoppBvTreeShapeBase : hkpBvTreeShape {
    const hkpMoppCode* m_code;
    const u8* m_moppData;
    u32 m_moppDataSize;
    hkVector4 m_codeInfoCopy __attribute__((aligned(16)));
    hkpMoppBvTreeShapeBase(int type, const hkpMoppCode* code) : hkpBvTreeShape(type, 0)
    {
        m_code = code;
        m_code->addReference();
        m_codeInfoCopy = code->m_info.m_offset;
        m_moppData = code->m_data.begin();
        m_moppDataSize = code->getCodeSize();
    }
    ~hkpMoppBvTreeShapeBase() { m_code->removeReference(); }
    virtual void queryAabb() const;
};
struct hkpMoppBvTreeShape : hkpMoppBvTreeShapeBase {
    hkpSingleShapeContainer m_child;
    hkpMoppBvTreeShape(const hkpShapeCollection* collection, const hkpMoppCode* code);
    virtual void getAabb() const;
    virtual ~hkpMoppBvTreeShape();
};
hkpMoppBvTreeShape::~hkpMoppBvTreeShape() {}
// The D2 and D1 destructors (identical code): plain functions that run the
// inline destructor, so this file emits no D0 or vtable.
