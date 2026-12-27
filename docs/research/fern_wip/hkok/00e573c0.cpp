// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }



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
};
struct hkpShape : hkReferencedObject {
    u32 m_userData;
    int m_type;
    hkpShape(int type) : m_userData(0), m_type(type) {}
    virtual ~hkpShape() {}
    virtual void getAabb() const;
};
struct hkpSphereRepShape : hkpShape {
    hkpSphereRepShape(int type) : hkpShape(type) {}
    virtual void getCollisionSpheres() const;
};
struct hkpConvexShape : hkpSphereRepShape {
    float m_radius;
    hkpConvexShape(int type, float radius) : hkpSphereRepShape(type) { m_radius = radius; }
    virtual void getSupportingVertex() const;
};
template <class T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
    ~hkArray();
};
struct hkpConstraintAtom {
    u16 m_type;
    hkpConstraintAtom(int type) : m_type(type) {}
};
struct hkMatrix3 {
    hkVector4 m_col0;
    hkVector4 m_col1;
    hkVector4 m_col2;
    hkVector4& getColumn(int i) { return (&m_col0)[i]; }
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
struct hkRotation : hkMatrix3 {};
struct hkTransform {
    hkRotation m_rotation;
    hkVector4 m_translation;
    void setIdentity()
    {
        m_rotation.setIdentity();
        m_translation.setZero4();
    }
};
struct hkpSetLocalTransformsConstraintAtom : hkpConstraintAtom {
    hkTransform m_transformA __attribute__((aligned(16)));
    hkTransform m_transformB;
    hkpSetLocalTransformsConstraintAtom() : hkpConstraintAtom(2) {}
};
struct hkUFloat8 {
    u8 m_value;
    hkUFloat8& operator=(const float& f) __asm__("fn_00cb71f4");
};
struct hkpSetupStabilizationAtom : hkpConstraintAtom {
    u8 m_enabled;
    hkpSetupStabilizationAtom() : hkpConstraintAtom(12) {}
};
struct hkpBallSocketConstraintAtom : hkpConstraintAtom {
    u8 m_solvingMethod;
    hkUFloat8 m_bodiesToNotify;
    float m_maxImpulse;
    hkpBallSocketConstraintAtom() : hkpConstraintAtom(5)
    {
        m_solvingMethod = 0;
        m_bodiesToNotify = 1.0f;
        m_maxImpulse = 3.40282e38f;
    }
};
struct hkpConstraintData : hkReferencedObject {
    u32 m_userData;
    hkpConstraintData() : m_userData(0) {}
    virtual void k0();
};
struct MotA { };
struct hkpSetLocalRotationsAtom : hkpConstraintAtom { hkRotation m_rotationA __attribute__((aligned(16))); hkRotation m_rotationB; hkpSetLocalRotationsAtom() : hkpConstraintAtom(4) {} };
struct Mo : hkpConstraintAtom { u8 m_en; u8 m_axis; u16 a4, a6, a8; float a12; void* a16; Mo() : hkpConstraintAtom(18) { m_en = 1; a4 = 0; a6 = 0; } };
struct Fr : hkpConstraintAtom { u8 m_en; u8 m_first; u8 m_num; float m_f; Fr() : hkpConstraintAtom(17) { m_en = 1; m_num = 1; } };
struct Li : hkpConstraintAtom { u8 m_en; u8 m_ax; float m_min, m_max, m_tau; Li() : hkpConstraintAtom(14) { m_en = 1; } };
struct LH : hkpConstraintData { struct At { hkpSetLocalTransformsConstraintAtom m_t; Mo m_m; Fr m_f; Li m_l; hkpSetupStabilizationAtom m_s; hkpBallSocketConstraintAtom m_b; } __attribute__((aligned(16)));
  At m_atoms; LH(); virtual void k1(); };
LH::LH() { m_atoms.m_t.m_transformA.setIdentity(); m_atoms.m_t.m_transformB.setIdentity(); m_atoms.m_s.m_enabled = 0; m_atoms.m_l.m_ax = 0; m_atoms.m_l.m_min = -3.14159265f; m_atoms.m_l.m_max = 3.14159265f; m_atoms.m_l.m_tau = 1.0f; m_atoms.m_f.m_first = 0; m_atoms.m_f.m_num = 1; m_atoms.m_f.m_f = 0; m_atoms.m_m.a4 = 64; m_atoms.m_m.a6 = 68; m_atoms.m_m.a8 = 16; m_atoms.m_m.m_en = 0; m_atoms.m_m.a12 = 0; m_atoms.m_m.a16 = 0; m_atoms.m_m.m_axis = 0; }
// as ._ZN2LHC1Ev 00e573c0
// as ._ZN2LHC2Ev 00e575f4
