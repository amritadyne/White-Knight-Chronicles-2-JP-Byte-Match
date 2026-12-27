// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }



typedef vector float hkQuadReal;
struct hkVector4_00e5ad5c {
    hkQuadReal m_quad;
    void operator=(const hkVector4_00e5ad5c& v) { m_quad = v.m_quad; }
    void setAdd4(const hkVector4_00e5ad5c& a, const hkVector4_00e5ad5c& b) { m_quad = vec_add(a.m_quad, b.m_quad); }
    void setSub4(const hkVector4_00e5ad5c& a, const hkVector4_00e5ad5c& b) { m_quad = vec_sub(a.m_quad, b.m_quad); }
    void setMul4(const hkVector4_00e5ad5c& a, const hkVector4_00e5ad5c& b) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, b.m_quad, z); }
    void setZero4() { const hkQuadReal z = {0, 0, 0, 0}; m_quad = z; }
    void setAll(float a)
    {
        union { hkQuadReal q; float r[4]; } t;
        t.r[0] = a;
        m_quad = vec_splat(t.q, 0);
    }
    float dot3(const hkVector4_00e5ad5c& v) const
    {
        const hkQuadReal z = {0, 0, 0, 0};
        hkQuadReal x = vec_madd(m_quad, v.m_quad, z);
        union { hkQuadReal q; float r[4]; } t;
        t.q = vec_add(vec_add(x, vec_sld(x, x, 8)), vec_sld(x, x, 4));
        return t.r[0];
    }
    void mul4(const hkVector4_00e5ad5c& a) { const hkQuadReal z = {0, 0, 0, 0}; m_quad = vec_madd(a.m_quad, m_quad, z); }
    float& operator()(int i) { return ((float*)&m_quad)[i]; }
};
struct hkBaseObject_00e5ad5c {
    virtual ~hkBaseObject_00e5ad5c() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject_00e5ad5c : hkBaseObject_00e5ad5c {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject_00e5ad5c() { m_referenceCount = 1; }
    virtual ~hkReferencedObject_00e5ad5c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpShape_00e5ad5c : hkReferencedObject_00e5ad5c {
    u32 m_userData;
    int m_type;
    hkpShape_00e5ad5c(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape_00e5ad5c() {}
    virtual void getAabb() const;
};
struct hkpSphereRepShape_00e5ad5c : hkpShape_00e5ad5c {
    hkpSphereRepShape_00e5ad5c(int type) : hkpShape_00e5ad5c(type) {}
    virtual void getCollisionSpheres() const;
};
struct hkpConvexShape_00e5ad5c : hkpSphereRepShape_00e5ad5c {
    float m_radius;
    hkpConvexShape_00e5ad5c(int type, float radius) : hkpSphereRepShape_00e5ad5c(type) { m_radius = radius; }
    virtual void getSupportingVertex() const;
};
template <class T_00e5ad5c> struct hkArray_00e5ad5c {
    T_00e5ad5c* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray_00e5ad5c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
    ~hkArray_00e5ad5c();
};
struct hkpConstraintAtom_00e5ad5c {
    u16 m_type;
    hkpConstraintAtom_00e5ad5c(int type) : m_type(type) {}
};
struct hkMatrix3_00e5ad5c {
    hkVector4_00e5ad5c m_col0;
    hkVector4_00e5ad5c m_col1;
    hkVector4_00e5ad5c m_col2;
    hkVector4_00e5ad5c& getColumn(int i) { return (&m_col0)[i]; }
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
struct hkRotation_00e5ad5c : hkMatrix3_00e5ad5c {};
struct hkTransform_00e5ad5c {
    hkRotation_00e5ad5c m_rotation;
    hkVector4_00e5ad5c m_translation;
    void setIdentity()
    {
        m_rotation.setIdentity();
        m_translation.setZero4();
    }
};
struct hkpSetLocalTransformsConstraintAtom_00e5ad5c : hkpConstraintAtom_00e5ad5c {
    hkTransform_00e5ad5c m_transformA __attribute__((aligned(16)));
    hkTransform_00e5ad5c m_transformB;
    hkpSetLocalTransformsConstraintAtom_00e5ad5c() : hkpConstraintAtom_00e5ad5c(2) {}
};
struct hkUFloat8_00e5ad5c {
    u8 m_value;
    hkUFloat8_00e5ad5c& operator=(const float& f) __asm__("fn_00cb71f4");
};
struct hkpSetupStabilizationAtom_00e5ad5c : hkpConstraintAtom_00e5ad5c {
    u8 m_enabled;
    hkpSetupStabilizationAtom_00e5ad5c() : hkpConstraintAtom_00e5ad5c(12) {}
};
struct hkpBallSocketConstraintAtom_00e5ad5c : hkpConstraintAtom_00e5ad5c {
    u8 m_solvingMethod;
    hkUFloat8_00e5ad5c m_bodiesToNotify;
    float m_maxImpulse;
    hkpBallSocketConstraintAtom_00e5ad5c() : hkpConstraintAtom_00e5ad5c(5)
    {
        m_solvingMethod = 0;
        m_bodiesToNotify = 1.0f;
        m_maxImpulse = 3.40282e38f;
    }
};
struct hkpConstraintData_00e5ad5c : hkReferencedObject_00e5ad5c {
    u32 m_userData;
    hkpConstraintData_00e5ad5c() : m_userData(0) {}
    virtual void k0();
};
struct MotA_00e5ad5c { };
struct hkpSetLocalRotationsAtom_00e5ad5c : hkpConstraintAtom_00e5ad5c { hkRotation_00e5ad5c m_rotationA __attribute__((aligned(16))); hkRotation_00e5ad5c m_rotationB; hkpSetLocalRotationsAtom_00e5ad5c() : hkpConstraintAtom_00e5ad5c(4) {} };
struct LMo_00e5ad5c : hkpConstraintAtom_00e5ad5c { u8 m_en; u8 m_ax; u16 a4, a6; float a8; void* a12; LMo_00e5ad5c() : hkpConstraintAtom_00e5ad5c(11) { m_en = 1; a4 = 0; a6 = 0; } };
struct LFr_00e5ad5c : hkpConstraintAtom_00e5ad5c { u8 m_en; u8 m_ax; float m_f; LFr_00e5ad5c() : hkpConstraintAtom_00e5ad5c(10) { m_en = 1; } }; struct Ang_00e5ad5c : hkpConstraintAtom_00e5ad5c { u8 m_a, m_n; Ang_00e5ad5c() : hkpConstraintAtom_00e5ad5c(13) {} };
struct Lin_00e5ad5c : hkpConstraintAtom_00e5ad5c { u8 m_axis; Lin_00e5ad5c() : hkpConstraintAtom_00e5ad5c(7) {} }; struct LinLim_00e5ad5c : hkpConstraintAtom_00e5ad5c { u8 m_axis; float m_min, m_max; LinLim_00e5ad5c() : hkpConstraintAtom_00e5ad5c(9) {} };
struct PR_00e5ad5c : hkpConstraintData_00e5ad5c { struct At_00e5ad5c { hkpSetLocalTransformsConstraintAtom_00e5ad5c m_t; LMo_00e5ad5c m_m; LFr_00e5ad5c m_f; Ang_00e5ad5c m_a; Lin_00e5ad5c m_l1, m_l2; LinLim_00e5ad5c m_ll; } __attribute__((aligned(16)));
  At_00e5ad5c m_atoms; PR_00e5ad5c(); virtual void k1(); };
PR_00e5ad5c::PR_00e5ad5c() { m_atoms.m_t.m_transformA.setIdentity(); m_atoms.m_t.m_transformB.setIdentity(); m_atoms.m_ll.m_axis = 0; m_atoms.m_f.m_f = 0; m_atoms.m_ll.m_min = -3.40282e38f; m_atoms.m_f.m_ax = 0; m_atoms.m_ll.m_max = 3.40282e38f; m_atoms.m_m.m_en = 0; m_atoms.m_m.a8 = 0; m_atoms.m_m.a12 = 0; m_atoms.m_m.m_ax = 0; m_atoms.m_m.a4 = 64; m_atoms.m_m.a6 = 68; m_atoms.m_a.m_a = 0; m_atoms.m_a.m_n = 3; m_atoms.m_l1.m_axis = 1; m_atoms.m_l2.m_axis = 2; }
// as ._ZN11PR_00e5ad5cC1Ev 00e5ad5c
// as ._ZN11PR_00e5ad5cC2Ev 00e5aee8
