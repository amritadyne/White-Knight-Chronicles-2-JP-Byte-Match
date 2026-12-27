// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f4958c { char m_bool; hkBool_00f4958c() {} hkBool_00f4958c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f4958c { int m_finishing; };
struct hkThreadMemory_00f4958c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f4958c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f4958c { hkBaseObject_00f4958c() { }  hkBaseObject_00f4958c(int) {} virtual ~hkBaseObject_00f4958c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f4958c : hkBaseObject_00f4958c {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f4958c() { m_referenceCount = 1; } 
    hkReferencedObject_00f4958c(hkFinishLoadedObjectFlag_00f4958c) {}
    virtual ~hkReferencedObject_00f4958c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f4958c* b = static_cast<hkReferencedObject_00f4958c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f4958c* b = static_cast<hkReferencedObject_00f4958c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f4958c> struct hkArray_00f4958c { T_00f4958c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f4958c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f4958c(hkFinishLoadedObjectFlag_00f4958c) {}
  ~hkArray_00f4958c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f4958c), 24); }
  T_00f4958c& operator[](int i) { return m_data[i]; } const T_00f4958c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f4958c* begin() { return m_data; }
  void pushBack(const T_00f4958c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f4958c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f4958c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const V4 g_0120e230; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); } static inline V4 d3(V4 a) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, a, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float ln(const hkV_00f4958c& a) { const V4 z = {0,0,0,0}; V4 l = d3(vec_ld(0, (const V4*)&a)); V4 s = vec_madd(isq(l), l, z); union { V4 q; float r[4]; } u; u.q = s; return u.r[0]; }
struct Rb_00f4958c { u8 z[432]; hkV_00f4958c m_432[2]; const hkV_00f4958c& lv() const { return m_432[0]; } }; struct VI_00f4958c { u32 z[6]; Rb_00f4958c* m_24; const hkV_00f4958c& g() const { return m_24->lv(); } float k() const; };
float VI_00f4958c::k() const { const hkV_00f4958c* v = (const hkV_00f4958c*)((const char*)m_24 + 432); return ln(*v) / 1000.0f * 3600.0f; }
// as ._ZNK11VI_00f4958c1kEv 00f4958c
