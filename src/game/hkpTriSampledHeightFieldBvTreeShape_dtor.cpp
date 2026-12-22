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
extern __thread tlsr_d0 tls_00de2f78_0;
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
        fn_00c8f930(tls_00de2f78_0.f_0, p, b->m_memSizeAndFlags, 40);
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
struct hkpBvTreeShape_d : hkpShape {
    u8 m_bvTreeType;
    virtual void queryAabb() const;
};
struct hkpTriSampledHeightFieldBvTreeShape : hkpBvTreeShape_d {
    hkpSingleShapeContainer m_childContainer;
    virtual void castRay() const;   // first: the key function, so the vtable is not emitted here
    virtual ~hkpTriSampledHeightFieldBvTreeShape();
};
hkpTriSampledHeightFieldBvTreeShape::~hkpTriSampledHeightFieldBvTreeShape()
{
}
