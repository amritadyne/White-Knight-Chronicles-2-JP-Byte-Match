// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }



typedef vector float hkQuadReal;
struct hkVector4_00e59f58 {
    hkQuadReal m_quad;
    void operator=(const hkVector4_00e59f58& v) { m_quad = v.m_quad; }
    void setAdd4(const hkVector4_00e59f58& a, const hkVector4_00e59f58& b) { m_quad = vec_add(a.m_quad, b.m_quad); }
    void setSub4(const hkVector4_00e59f58& a, const hkVector4_00e59f58& b) { m_quad = vec_sub(a.m_quad, b.m_quad); }
    void setMul4(const hkVector4_00e59f58& a, const hkVector4_00e59f58& b) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, b.m_quad, z); }
    void setZero4() { const hkQuadReal z = {0, 0, 0, 0}; m_quad = z; }
    void setAll(float a)
    {
        union { hkQuadReal q; float r[4]; } t;
        t.r[0] = a;
        m_quad = vec_splat(t.q, 0);
    }
    float dot3(const hkVector4_00e59f58& v) const
    {
        const hkQuadReal z = {0, 0, 0, 0};
        hkQuadReal x = vec_madd(m_quad, v.m_quad, z);
        union { hkQuadReal q; float r[4]; } t;
        t.q = vec_add(vec_add(x, vec_sld(x, x, 8)), vec_sld(x, x, 4));
        return t.r[0];
    }
    void mul4(const hkVector4_00e59f58& a) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, m_quad, z); }
    float& operator()(int i) { return ((float*)&m_quad)[i]; }
};
struct hkBaseObject_00e59f58 {
    virtual ~hkBaseObject_00e59f58() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject_00e59f58 : hkBaseObject_00e59f58 {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject_00e59f58() { m_referenceCount = 1; }
    virtual ~hkReferencedObject_00e59f58() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpShape_00e59f58 : hkReferencedObject_00e59f58 {
    u32 m_userData;
    int m_type;
    hkpShape_00e59f58(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape_00e59f58() {}
    virtual void getAabb() const;
};
struct hkpSphereRepShape_00e59f58 : hkpShape_00e59f58 {
    hkpSphereRepShape_00e59f58(int type) : hkpShape_00e59f58(type) {}
    virtual void getCollisionSpheres() const;
};
struct hkpConvexShape_00e59f58 : hkpSphereRepShape_00e59f58 {
    float m_radius;
    hkpConvexShape_00e59f58(int type, float radius) : hkpSphereRepShape_00e59f58(type) { m_radius = radius; }
    virtual void getSupportingVertex() const;
};
template <class T_00e59f58> struct hkArray_00e59f58 {
    T_00e59f58* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray_00e59f58() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
    ~hkArray_00e59f58();
};
struct hkpConstraintAtom_00e59f58 {
    u16 m_type;
    hkpConstraintAtom_00e59f58(int type) : m_type(type) {}
};
struct hkMatrix3_00e59f58 {
    hkVector4_00e59f58 m_col0;
    hkVector4_00e59f58 m_col1;
    hkVector4_00e59f58 m_col2;
    hkVector4_00e59f58& getColumn(int i) { return (&m_col0)[i]; }
    void setIdentity()
    {
        getColumn(0).setZero4();
        getColumn(1).setZero4();
        getColumn(2).setZero4();
        getColumn(0)(0) = 1.0f;
        getColumn(1)(1) = 1.0f;
        getColumn(2)(2) = 1.0f;
    }
};
struct hkRotation_00e59f58 : hkMatrix3_00e59f58 {};
struct hkTransform_00e59f58 {
    hkRotation_00e59f58 m_rotation;
    hkVector4_00e59f58 m_translation;
    void setIdentity()
    {
        m_rotation.setIdentity();
        m_translation.setZero4();
    }
};
struct hkpSetLocalTransformsConstraintAtom_00e59f58 : hkpConstraintAtom_00e59f58 {
    hkTransform_00e59f58 m_transformA __attribute__((aligned(16)));
    hkTransform_00e59f58 m_transformB;
    hkpSetLocalTransformsConstraintAtom_00e59f58() : hkpConstraintAtom_00e59f58(2) {}
};
struct hkUFloat8_00e59f58 {
    u8 m_value;
    hkUFloat8_00e59f58& operator=(const float& f) __asm__("fn_00cb71f4");
};
struct hkpSetupStabilizationAtom_00e59f58 : hkpConstraintAtom_00e59f58 {
    u8 m_enabled;
    hkpSetupStabilizationAtom_00e59f58() : hkpConstraintAtom_00e59f58(12) {}
};
struct hkpBallSocketConstraintAtom_00e59f58 : hkpConstraintAtom_00e59f58 {
    u8 m_solvingMethod;
    hkUFloat8_00e59f58 m_bodiesToNotify;
    float m_maxImpulse;
    hkpBallSocketConstraintAtom_00e59f58() : hkpConstraintAtom_00e59f58(5)
    {
        m_solvingMethod = 0;
        m_bodiesToNotify = 1.0f;
        m_maxImpulse = 3.40282e38f;
    }
};
struct hkpConstraintData_00e59f58 : hkReferencedObject_00e59f58 {
    u32 m_userData;
    hkpConstraintData_00e59f58() : m_userData(0) {}
    virtual void k0();
};
struct MotA_00e59f58 { };
struct hkpSetLocalRotationsAtom_00e59f58 : hkpConstraintAtom_00e59f58 { hkRotation_00e59f58 m_rotationA __attribute__((aligned(16))); hkRotation_00e59f58 m_rotationB; hkpSetLocalRotationsAtom_00e59f58() : hkpConstraintAtom_00e59f58(4) {} };
enum E16 { E0, E1 }; struct A2_00e59f58 { u16 m_type; A2_00e59f58(int t) : m_type(t) {} }; struct Br_00e59f58 : A2_00e59f58 { void* f; void* d; Br_00e59f58() : A2_00e59f58(1) {} void init(hkpConstraintData_00e59f58* d) __asm__("fn_00e551d4"); };
struct PP_00e59f58 : hkpConstraintData_00e59f58 { struct Ats_00e59f58 { Ats_00e59f58() {} Br_00e59f58 m_b; } m_at; void* m_24; float m_28; u8 m_32; hkTransform_00e59f58 m_t0 __attribute__((aligned(16))); hkTransform_00e59f58 m_t1; PP_00e59f58(); virtual void k1(); };
PP_00e59f58::PP_00e59f58() : m_24(0), m_28(0) { m_24 = 0; m_28 = 0; m_32 = 1; m_t0.setIdentity(); m_t1.setIdentity(); m_at.m_b.init(this); }
// as ._ZN11PP_00e59f58C1Ev 00e59f58
// as ._ZN11PP_00e59f58C2Ev 00e5a194
