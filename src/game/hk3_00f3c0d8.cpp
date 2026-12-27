// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3c0d8 { char m_bool; hkBool_00f3c0d8() {} hkBool_00f3c0d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3c0d8 { int m_finishing; };
struct hkThreadMemory_00f3c0d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3c0d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3c0d8 { hkBaseObject_00f3c0d8() {} virtual ~hkBaseObject_00f3c0d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f3c0d8 : hkBaseObject_00f3c0d8 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f3c0d8() : m_referenceCount(1) {} hkReferencedObject_00f3c0d8(const hkReferencedObject_00f3c0d8&) { m_referenceCount = 1; }
    hkReferencedObject_00f3c0d8(hkFinishLoadedObjectFlag_00f3c0d8) {}
    virtual ~hkReferencedObject_00f3c0d8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3c0d8* b = static_cast<hkReferencedObject_00f3c0d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3c0d8* b = static_cast<hkReferencedObject_00f3c0d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3c0d8> struct hkArray_00f3c0d8 { T_00f3c0d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3c0d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3c0d8(hkFinishLoadedObjectFlag_00f3c0d8) {}
  ~hkArray_00f3c0d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3c0d8), 24); }
  T_00f3c0d8& operator[](int i) { return m_data[i]; } const T_00f3c0d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3c0d8* begin() { return m_data; }
  void pushBack(const T_00f3c0d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3c0d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f3c0d8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const V4 g_0120e230; extern const V4 g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = dt3(l_, l_); return x0(vec_madd(isq(l), l, z)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Mc_00f3c0d8 { float z[6]; float m_24; }; extern const Mc_00f3c0d8 lbl_0141e160;
void f_00f3c0d8(const hkV_00f3c0d8& a, const hkV_00f3c0d8& b, const hkV_00f3c0d8& u, float r, hkV_00f3c0d8& o) { const V4 z = {0,0,0,0}; V4 d = vec_sub(b.q, a.q); const float l = lq(d); if (l > lbl_0141e160.m_24) { const float s = l / r * -0.5f; const float k = r / l; V4 h = vec_madd(u.q, spl(s), z); const float m = lq(h); if (m > r) h = vec_madd(h, spl(r / m), z); o.q = vec_madd(d, spl(k), h); } else o.q = d; }
// as ._Z10f_00f3c0d8RK12hkV_00f3c0d8S1_S1_fRS_ 00f3c0d8
