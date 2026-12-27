// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00eddec8 { char m_bool; hkBool_00eddec8() {} hkBool_00eddec8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00eddec8 { int m_finishing; };
struct hkThreadMemory_00eddec8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00eddec8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00eddec8 { hkBaseObject_00eddec8() { }  hkBaseObject_00eddec8(int) {} virtual ~hkBaseObject_00eddec8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00eddec8 : hkBaseObject_00eddec8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00eddec8() : m_referenceCount(1) {} 
    hkReferencedObject_00eddec8(hkFinishLoadedObjectFlag_00eddec8) {}
    virtual ~hkReferencedObject_00eddec8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00eddec8* b = static_cast<hkReferencedObject_00eddec8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00eddec8* b = static_cast<hkReferencedObject_00eddec8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00eddec8> struct hkArray_00eddec8 { T_00eddec8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00eddec8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00eddec8(hkFinishLoadedObjectFlag_00eddec8) {}
  ~hkArray_00eddec8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00eddec8), 24); }
  T_00eddec8& operator[](int i) { return m_data[i]; } const T_00eddec8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00eddec8* begin() { return m_data; }
  void pushBack(const T_00eddec8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00eddec8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00eddec8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 dt3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } typedef __vector unsigned char VB; extern const VB g_012225c0, g_012225d0; static inline V4 crs(V4 a, V4 b) { V4 a1 = vec_perm(a, a, g_012225c0); V4 b1 = vec_perm(b, b, g_012225d0); V4 b2 = vec_perm(b, b, g_012225c0); V4 a2 = vec_perm(a, a, g_012225d0); return vec_nmsub(a2, b2, vec_madd(a1, b1, z4())); } static inline V4 crt(V4 a, V4 b) { V4 x = vec_madd(vec_perm(b, b, g_012225d0), vec_perm(a, a, g_012225c0), z4()); return vec_nmsub(vec_perm(b, b, g_012225c0), vec_perm(a, a, g_012225d0), x); } static inline void mu(V4& v, float f) { v = vec_madd(v, spl(f), z4()); } static inline void mh(hkV_00eddec8& v, float f) { union { V4 q; float r[4]; } u; u.r[0] = f; v.q = vec_madd(v.q, vec_splat(u.q, 0), z4()); } static inline void cx(hkV_00eddec8& o, const hkV_00eddec8& a, const hkV_00eddec8& b) { o.q = crs(a.q, b.q); } struct Rt_00eddec8 { hkV_00eddec8 c0, c1, c2, c3; hkV_00eddec8& operator[](int i) { return (&c0)[i]; } }; static inline void sw(float& a, float& b) { float t = a; a = b; b = t; }
void f_00eddec8(const hkV_00eddec8* p, const float* m, Rt_00eddec8& o, hkV_00eddec8& n) { V4 e0 = vec_sub(p[2].q, p[1].q); V4 e1 = vec_sub(p[0].q, p[2].q); V4 e2 = vec_sub(p[1].q, p[0].q); V4 c = crs(e0, e1); mu(c, m[3]); n.q = c; mu(e0, m[0]); mu(e1, m[1]); mu(e2, m[2]); V4 a0 = crs(e0, c); V4 a1 = crs(e1, c); V4 a2 = crs(e2, c); o[0].q = a0; o[1].q = a1; o[2].q = a2; sw(o[1](0), o[0](1)); sw(o[2](0), o[0](2)); sw(o[2](1), o[1](2));  o[0](3) = n(0); o[1](3) = n(1); o[2](3) = n(2); o[3].q = z4(); o[3](0) = -m[0] * m[4]; }
// as ._Z10f_00eddec8PK12hkV_00eddec8PKfR11Rt_00eddec8RS_ 00eddec8
