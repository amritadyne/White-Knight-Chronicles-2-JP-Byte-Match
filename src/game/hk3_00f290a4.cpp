// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f290a4 { char m_bool; hkBool_00f290a4() {} hkBool_00f290a4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f290a4 { int m_finishing; };
struct hkThreadMemory_00f290a4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f290a4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f290a4 { hkBaseObject_00f290a4() { }  hkBaseObject_00f290a4(int) {} virtual ~hkBaseObject_00f290a4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f290a4 : hkBaseObject_00f290a4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f290a4() : m_referenceCount(1) {} 
    hkReferencedObject_00f290a4(hkFinishLoadedObjectFlag_00f290a4) {}
    virtual ~hkReferencedObject_00f290a4() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f290a4* b = static_cast<hkReferencedObject_00f290a4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f290a4* b = static_cast<hkReferencedObject_00f290a4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f290a4> struct hkArray_00f290a4 { T_00f290a4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f290a4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f290a4(hkFinishLoadedObjectFlag_00f290a4) {}
  ~hkArray_00f290a4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f290a4), 24); }
  T_00f290a4& operator[](int i) { return m_data[i]; } const T_00f290a4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f290a4* begin() { return m_data; }
  void pushBack(const T_00f290a4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f290a4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f290a4 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const V4 g_0120e230; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); } static inline V4 d3(V4 a) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, a, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = d3(l_); V4 s = vec_madd(isq(l), l, z); union { V4 q; float r[4]; } u; u.q = s; return u.r[0]; } static inline float ln(const hkV_00f290a4& a) { const V4 z = {0,0,0,0}; V4 l = d3(vec_ld(0, (const V4*)&a)); V4 s = vec_madd(isq(l), l, z); union { V4 q; float r[4]; } u; u.q = s; return u.r[0]; } struct Tf_00f290a4; extern "C" void fn_00c8e19c(hkV_00f290a4& o, const Tf_00f290a4& t, const hkV_00f290a4& v); extern "C" void fn_00c8dfb4(hkV_00f290a4& o, const Tf_00f290a4& t, const hkV_00f290a4& v); struct Bd_00f290a4 { u8 z[240]; u32 m_240; const Tf_00f290a4& t() const { return (const Tf_00f290a4&)m_240; } }; struct SA_00f290a4 { u32 z[6]; Bd_00f290a4* m_24; Bd_00f290a4* m_28; u32 y[4]; hkV_00f290a4 m_48, m_64; float m_80; void s(const hkV_00f290a4& a, const hkV_00f290a4& b); };
void SA_00f290a4::s(const hkV_00f290a4& a, const hkV_00f290a4& b) { m_48 = a; m_64 = b; Bd_00f290a4* x = m_24; Bd_00f290a4* y = m_28; hkV_00f290a4 p, q; fn_00c8dfb4(p, x->t(), a); fn_00c8dfb4(q, y->t(), b); m_80 = lq(vec_sub(p.q, q.q)); }
// as ._ZN11SA_00f290a41sERK12hkV_00f290a4S2_ 00f290a4
