// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }



typedef vector float hkQuadReal;
struct hkVector4_00e573c0 {
    hkQuadReal m_quad;
    void operator=(const hkVector4_00e573c0& v) { m_quad = v.m_quad; }
    void setAdd4(const hkVector4_00e573c0& a, const hkVector4_00e573c0& b) { m_quad = vec_add(a.m_quad, b.m_quad); }
    void setSub4(const hkVector4_00e573c0& a, const hkVector4_00e573c0& b) { m_quad = vec_sub(a.m_quad, b.m_quad); }
    void setMul4(const hkVector4_00e573c0& a, const hkVector4_00e573c0& b) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, b.m_quad, z); }
    void setZero4() { const hkQuadReal z = {0, 0, 0, 0}; m_quad = z; }
    void setAll(float a)
    {
        union { hkQuadReal q; float r[4]; } t;
        t.r[0] = a;
        m_quad = vec_splat(t.q, 0);
    }
    float dot3(const hkVector4_00e573c0& v) const
    {
        const hkQuadReal z = {0, 0, 0, 0};
        hkQuadReal x = vec_madd(m_quad, v.m_quad, z);
        union { hkQuadReal q; float r[4]; } t;
        t.q = vec_add(vec_add(x, vec_sld(x, x, 8)), vec_sld(x, x, 4));
        return t.r[0];
    }
    void mul4(const hkVector4_00e573c0& a) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, m_quad, z); }
    float& operator()(int i) { return ((float*)&m_quad)[i]; }
};
struct hkBaseObject_00e573c0 {
    virtual ~hkBaseObject_00e573c0() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject_00e573c0 : hkBaseObject_00e573c0 {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject_00e573c0() { m_referenceCount = 1; }
    virtual ~hkReferencedObject_00e573c0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpShape_00e573c0 : hkReferencedObject_00e573c0 {
    u32 m_userData;
    int m_type;
    hkpShape_00e573c0(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape_00e573c0() {}
    virtual void getAabb() const;
};
struct hkpSphereRepShape_00e573c0 : hkpShape_00e573c0 {
    hkpSphereRepShape_00e573c0(int type) : hkpShape_00e573c0(type) {}
    virtual void getCollisionSpheres() const;
};
struct hkpConvexShape_00e573c0 : hkpSphereRepShape_00e573c0 {
    float m_radius;
    hkpConvexShape_00e573c0(int type, float radius) : hkpSphereRepShape_00e573c0(type) { m_radius = radius; }
    virtual void getSupportingVertex() const;
};
template <class T_00e573c0> struct hkArray_00e573c0 {
    T_00e573c0* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray_00e573c0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
    ~hkArray_00e573c0();
};
struct hkpConstraintAtom_00e573c0 {
    u16 m_type;
    hkpConstraintAtom_00e573c0(int type) : m_type(type) {}
};
struct hkMatrix3_00e573c0 {
    hkVector4_00e573c0 m_col0;
    hkVector4_00e573c0 m_col1;
    hkVector4_00e573c0 m_col2;
    hkVector4_00e573c0& getColumn(int i) { return (&m_col0)[i]; }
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
struct hkRotation_00e573c0 : hkMatrix3_00e573c0 {};
struct hkTransform_00e573c0 {
    hkRotation_00e573c0 m_rotation;
    hkVector4_00e573c0 m_translation;
    void setIdentity()
    {
        m_rotation.setIdentity();
        m_translation.setZero4();
    }
};
struct hkpSetLocalTransformsConstraintAtom_00e573c0 : hkpConstraintAtom_00e573c0 {
    hkTransform_00e573c0 m_transformA __attribute__((aligned(16)));
    hkTransform_00e573c0 m_transformB;
    hkpSetLocalTransformsConstraintAtom_00e573c0() : hkpConstraintAtom_00e573c0(2) {}
};
struct hkUFloat8_00e573c0 {
    u8 m_value;
    hkUFloat8_00e573c0& operator=(const float& f) __asm__("fn_00cb71f4");
};
struct hkpSetupStabilizationAtom_00e573c0 : hkpConstraintAtom_00e573c0 {
    u8 m_enabled;
    hkpSetupStabilizationAtom_00e573c0() : hkpConstraintAtom_00e573c0(12) {}
};
struct hkpBallSocketConstraintAtom_00e573c0 : hkpConstraintAtom_00e573c0 {
    u8 m_solvingMethod;
    hkUFloat8_00e573c0 m_bodiesToNotify;
    float m_maxImpulse;
    hkpBallSocketConstraintAtom_00e573c0() : hkpConstraintAtom_00e573c0(5)
    {
        m_solvingMethod = 0;
        m_bodiesToNotify = 1.0f;
        m_maxImpulse = 3.40282e38f;
    }
};
struct hkpConstraintData_00e573c0 : hkReferencedObject_00e573c0 {
    u32 m_userData;
    hkpConstraintData_00e573c0() : m_userData(0) {}
    virtual void k0();
};
struct MotA_00e573c0 { };
struct hkpSetLocalRotationsAtom_00e573c0 : hkpConstraintAtom_00e573c0 { hkRotation_00e573c0 m_rotationA __attribute__((aligned(16))); hkRotation_00e573c0 m_rotationB; hkpSetLocalRotationsAtom_00e573c0() : hkpConstraintAtom_00e573c0(4) {} };
struct Mo_00e573c0 : hkpConstraintAtom_00e573c0 { u8 m_en; u8 m_axis; u16 a4, a6, a8; float a12; void* a16; Mo_00e573c0() : hkpConstraintAtom_00e573c0(18) { m_en = 1; a4 = 0; a6 = 0; } };
struct Fr_00e573c0 : hkpConstraintAtom_00e573c0 { u8 m_en; u8 m_first; u8 m_num; float m_f; Fr_00e573c0() : hkpConstraintAtom_00e573c0(17) { m_en = 1; m_num = 1; } };
struct Li_00e573c0 : hkpConstraintAtom_00e573c0 { u8 m_en; u8 m_ax; float m_min, m_max, m_tau; Li_00e573c0() : hkpConstraintAtom_00e573c0(14) { m_en = 1; } };
struct LH_00e573c0 : hkpConstraintData_00e573c0 { struct At_00e573c0 { hkpSetLocalTransformsConstraintAtom_00e573c0 m_t; Mo_00e573c0 m_m; Fr_00e573c0 m_f; Li_00e573c0 m_l; hkpSetupStabilizationAtom_00e573c0 m_s; hkpBallSocketConstraintAtom_00e573c0 m_b; } __attribute__((aligned(16)));
  At_00e573c0 m_atoms; LH_00e573c0(); virtual void k1(); };
LH_00e573c0::LH_00e573c0() { m_atoms.m_t.m_transformA.setIdentity(); m_atoms.m_t.m_transformB.setIdentity(); m_atoms.m_s.m_enabled = 0; m_atoms.m_l.m_ax = 0; m_atoms.m_l.m_min = -3.14159265f; m_atoms.m_l.m_max = 3.14159265f; m_atoms.m_l.m_tau = 1.0f; m_atoms.m_f.m_first = 0; m_atoms.m_f.m_num = 1; m_atoms.m_f.m_f = 0; m_atoms.m_m.a4 = 64; m_atoms.m_m.a6 = 68; m_atoms.m_m.a8 = 16; m_atoms.m_m.m_en = 0; m_atoms.m_m.a12 = 0; m_atoms.m_m.a16 = 0; m_atoms.m_m.m_axis = 0; }
// as ._ZN11LH_00e573c0C1Ev 00e573c0
// as ._ZN11LH_00e573c0C2Ev 00e575f4
