// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dc4cd0 { char m_bool; hkBool_00dc4cd0() {} hkBool_00dc4cd0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dc4cd0 { int m_finishing; };
struct hkThreadMemory_00dc4cd0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dc4cd0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dc4cd0 { hkBaseObject_00dc4cd0() { }  hkBaseObject_00dc4cd0(int) {} virtual ~hkBaseObject_00dc4cd0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dc4cd0 : hkBaseObject_00dc4cd0 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dc4cd0() { m_referenceCount = 1; } hkReferencedObject_00dc4cd0(const hkReferencedObject_00dc4cd0&) { m_referenceCount = 1; }
    hkReferencedObject_00dc4cd0(hkFinishLoadedObjectFlag_00dc4cd0) {}
    virtual ~hkReferencedObject_00dc4cd0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dc4cd0* b = static_cast<hkReferencedObject_00dc4cd0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dc4cd0* b = static_cast<hkReferencedObject_00dc4cd0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dc4cd0> struct hkArray_00dc4cd0 { T_00dc4cd0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dc4cd0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dc4cd0(hkFinishLoadedObjectFlag_00dc4cd0) {}
  ~hkArray_00dc4cd0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dc4cd0), 24); }
  T_00dc4cd0& operator[](int i) { return m_data[i]; } const T_00dc4cd0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dc4cd0* begin() { return m_data; }
  void pushBack(const T_00dc4cd0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dc4cd0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dc4cd0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void sn(const hkV_00dc4cd0& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Tf_00dc4cd0 { hkV_00dc4cd0 c[4]; }; static inline void ro(hkV_00dc4cd0& o, const Tf_00dc4cd0& t, const hkV_00dc4cd0& v) { V4 r = vec_madd(vec_splat(v.q, 0), t.c[0].q, z4()); r = vec_madd(vec_splat(v.q, 1), t.c[1].q, r); o.q = vec_madd(vec_splat(v.q, 2), t.c[2].q, r); } struct Cd_00dc4cd0 { u32 z[2]; const Tf_00dc4cd0* m_8; }; struct Hi_00dc4cd0 { hkV_00dc4cd0 n; float m_16; }; struct Cp_00dc4cd0 { hkV_00dc4cd0 p, n; const Cd_00dc4cd0* a; const Cd_00dc4cd0* b; }; struct Co_00dc4cd0 { virtual void o0(); virtual void o1(); virtual void ad(const Cp_00dc4cd0& c); float m_4; }; struct HR_00dc4cd0 { u32 y; float m_4; u32 z[2]; hkV_00dc4cd0 m_16; float m_32; u32 x[3]; hkV_00dc4cd0 m_48; const Cd_00dc4cd0* m_64; Co_00dc4cd0* m_68; void ah(const Cd_00dc4cd0* k, const Hi_00dc4cd0& h); }; static inline float mi(float a, float b) { return (float)__fsel(a - b, b, a); } static inline float mj(float a, float b) { return (float)__fsel(b - a, a, b); } void HR_00dc4cd0::ah(const Cd_00dc4cd0* k, const Hi_00dc4cd0& h) { Cp_00dc4cd0 c; c.b = k; c.p.q = vec_madd(m_48.q, spl(h.m_16), m_16.q); c.a = m_64; ro(c.n, *k->m_8, h.n); c.p.q = vec_madd(c.n.q, spl(-m_32), c.p.q); c.n(3) = h.m_16; m_68->ad(c); m_4 = mj(m_4, m_68->m_4); }
// as ._ZN11HR_00dc4cd02ahEPK11Cd_00dc4cd0RK11Hi_00dc4cd0 00dc4cd0
