// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }



typedef vector float hkQuadReal;
struct hkVector4_00e60e60 {
    hkQuadReal m_quad;
    void operator=(const hkVector4_00e60e60& v) { m_quad = v.m_quad; }
    void setAdd4(const hkVector4_00e60e60& a, const hkVector4_00e60e60& b) { m_quad = vec_add(a.m_quad, b.m_quad); }
    void setSub4(const hkVector4_00e60e60& a, const hkVector4_00e60e60& b) { m_quad = vec_sub(a.m_quad, b.m_quad); }
    void setMul4(const hkVector4_00e60e60& a, const hkVector4_00e60e60& b) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, b.m_quad, z); }
    void setZero4() { const hkQuadReal z = {0, 0, 0, 0}; m_quad = z; }
    void setAll(float a)
    {
        union { hkQuadReal q; float r[4]; } t;
        t.r[0] = a;
        m_quad = vec_splat(t.q, 0);
    }
    float dot3(const hkVector4_00e60e60& v) const
    {
        const hkQuadReal z = {0, 0, 0, 0};
        hkQuadReal x = vec_madd(m_quad, v.m_quad, z);
        union { hkQuadReal q; float r[4]; } t;
        t.q = vec_add(vec_add(x, vec_sld(x, x, 8)), vec_sld(x, x, 4));
        return t.r[0];
    }
    void mul4(const hkVector4_00e60e60& a) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, m_quad, z); }
    float& operator()(int i) { return ((float*)&m_quad)[i]; }
};
struct hkBaseObject_00e60e60 {
    virtual ~hkBaseObject_00e60e60() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject_00e60e60 : hkBaseObject_00e60e60 {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject_00e60e60() { m_referenceCount = 1; }
    virtual ~hkReferencedObject_00e60e60() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpShape_00e60e60 : hkReferencedObject_00e60e60 {
    u32 m_userData;
    int m_type;
    hkpShape_00e60e60(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape_00e60e60() {}
    virtual void getAabb() const;
};
struct hkpSphereRepShape_00e60e60 : hkpShape_00e60e60 {
    hkpSphereRepShape_00e60e60(int type) : hkpShape_00e60e60(type) {}
    virtual void getCollisionSpheres() const;
};
struct hkpConvexShape_00e60e60 : hkpSphereRepShape_00e60e60 {
    float m_radius;
    hkpConvexShape_00e60e60(int type, float radius) : hkpSphereRepShape_00e60e60(type) { m_radius = radius; }
    virtual void getSupportingVertex() const;
};
template <class T_00e60e60> struct hkArray_00e60e60 {
    T_00e60e60* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray_00e60e60() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
    ~hkArray_00e60e60();
};
struct hkpConstraintAtom_00e60e60 {
    u16 m_type;
    hkpConstraintAtom_00e60e60(int type) : m_type(type) {}
};
struct hkMatrix3_00e60e60 {
    hkVector4_00e60e60 m_col0;
    hkVector4_00e60e60 m_col1;
    hkVector4_00e60e60 m_col2;
    hkVector4_00e60e60& getColumn(int i) { return (&m_col0)[i]; }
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
struct hkRotation_00e60e60 : hkMatrix3_00e60e60 {};
struct hkTransform_00e60e60 {
    hkRotation_00e60e60 m_rotation;
    hkVector4_00e60e60 m_translation;
    void setIdentity()
    {
        m_rotation.setIdentity();
        m_translation.setZero4();
    }
};
struct hkpSetLocalTransformsConstraintAtom_00e60e60 : hkpConstraintAtom_00e60e60 {
    hkTransform_00e60e60 m_transformA __attribute__((aligned(16)));
    hkTransform_00e60e60 m_transformB;
    hkpSetLocalTransformsConstraintAtom_00e60e60() : hkpConstraintAtom_00e60e60(2) {}
};
struct hkUFloat8_00e60e60 {
    u8 m_value;
    hkUFloat8_00e60e60& operator=(const float& f) __asm__("fn_00cb71f4");
};
struct hkpSetupStabilizationAtom_00e60e60 : hkpConstraintAtom_00e60e60 {
    u8 m_enabled;
    hkpSetupStabilizationAtom_00e60e60() : hkpConstraintAtom_00e60e60(12) {}
};
struct hkpBallSocketConstraintAtom_00e60e60 : hkpConstraintAtom_00e60e60 {
    u8 m_solvingMethod;
    hkUFloat8_00e60e60 m_bodiesToNotify;
    float m_maxImpulse;
    hkpBallSocketConstraintAtom_00e60e60() : hkpConstraintAtom_00e60e60(5)
    {
        m_solvingMethod = 0;
        m_bodiesToNotify = 1.0f;
        m_maxImpulse = 3.40282e38f;
    }
};
struct hkpConstraintData_00e60e60 : hkReferencedObject_00e60e60 {
    u32 m_userData;
    hkpConstraintData_00e60e60() : m_userData(0) {}
    virtual void k0();
};
struct MotA_00e60e60 { };
struct hkpSetLocalRotationsAtom_00e60e60 : hkpConstraintAtom_00e60e60 { hkRotation_00e60e60 m_rotationA __attribute__((aligned(16))); hkRotation_00e60e60 m_rotationB; hkpSetLocalRotationsAtom_00e60e60() : hkpConstraintAtom_00e60e60(4) {} };
struct Tw_00e60e60 : hkpConstraintAtom_00e60e60 { u8 m_en; u8 m_ax; u8 m_ref; float m_min, m_max, m_tau; Tw_00e60e60() : hkpConstraintAtom_00e60e60(15) { m_en = 1; } };
struct Co_00e60e60 : hkpConstraintAtom_00e60e60 { u8 m_en; u8 m_ax; u8 m_ref; u8 m_mode; u8 m_off; float m_min, m_max, m_tau; Co_00e60e60() : hkpConstraintAtom_00e60e60(16) { m_en = 1; m_off = 0; } };
struct RL_00e60e60 : hkpConstraintData_00e60e60 { struct At_00e60e60 { hkpSetLocalRotationsAtom_00e60e60 m_r; Tw_00e60e60 m_tw; Co_00e60e60 m_co; Co_00e60e60 m_pl; } __attribute__((aligned(16)));
  At_00e60e60 m_atoms; RL_00e60e60(); virtual void k1(); };
RL_00e60e60::RL_00e60e60() { m_atoms.m_r.m_rotationA.setIdentity(); m_atoms.m_r.m_rotationB.setIdentity(); m_atoms.m_tw.m_ax = 0; m_atoms.m_tw.m_ref = 1; m_atoms.m_tw.m_min = -0.5235988f; m_atoms.m_tw.m_max = 0.5235988f; m_atoms.m_co.m_min = -100.0f; m_atoms.m_tw.m_tau = 0.8f; m_atoms.m_co.m_ax = 0; m_atoms.m_co.m_ref = 0; m_atoms.m_co.m_off = 16; m_atoms.m_co.m_max = 1.0f; m_atoms.m_co.m_mode = 0; m_atoms.m_co.m_tau = 0.8f; m_atoms.m_pl.m_ax = 0; m_atoms.m_pl.m_ref = 1; m_atoms.m_pl.m_mode = 1; m_atoms.m_pl.m_min = -0.025f; m_atoms.m_pl.m_max = 0.025f; m_atoms.m_pl.m_tau = 0.8f; }
// as ._ZN11RL_00e60e60C1Ev 00e60e60
// as ._ZN11RL_00e60e60C2Ev 00e60fb4
