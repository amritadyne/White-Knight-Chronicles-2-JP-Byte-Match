// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f71dd0 { char m_bool; hkBool_00f71dd0() {} hkBool_00f71dd0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f71dd0 { int m_finishing; };
struct hkThreadMemory_00f71dd0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f71dd0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f71dd0 {  virtual ~hkBaseObject_00f71dd0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f71dd0 : hkBaseObject_00f71dd0 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f71dd0() : m_referenceCount(1) {} 
    hkReferencedObject_00f71dd0(hkFinishLoadedObjectFlag_00f71dd0) {}
    virtual ~hkReferencedObject_00f71dd0() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f71dd0* b = static_cast<hkReferencedObject_00f71dd0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f71dd0* b = static_cast<hkReferencedObject_00f71dd0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f71dd0> struct hkArray_00f71dd0 { T_00f71dd0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f71dd0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f71dd0(hkFinishLoadedObjectFlag_00f71dd0) {}
  ~hkArray_00f71dd0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f71dd0), 24); }
  T_00f71dd0& operator[](int i) { return m_data[i]; } const T_00f71dd0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f71dd0* begin() { return m_data; }
  void pushBack(const T_00f71dd0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f71dd0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f71dd0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
struct A1_00f71dd0 { u32 z[4]; hkV_00f71dd0 m_16; u32 y[8]; }; struct A2_00f71dd0 { u32 z[4]; hkV_00f71dd0 m_16; u32 y[8]; hkV_00f71dd0 m_64; u32 w[8]; }; static inline void mu(hkV_00f71dd0& v, float f) { const V4 z = {0,0,0,0}; V4 s = spl(f); v.q = vec_madd(v.q, s, z); } struct XX_00f71dd0 { u32 z[4]; hkArray_00f71dd0<A1_00f71dd0> m_16; hkArray_00f71dd0<A2_00f71dd0> m_28; void s(float f); };
void XX_00f71dd0::s(float f) { hkArray_00f71dd0<A1_00f71dd0>& a = m_16; hkArray_00f71dd0<A2_00f71dd0>& b = m_28; for (int i = 0; i < a.getSize(); i++) mu(a[i].m_16, f); for (int i = 0; i < b.getSize(); i++) { mu(b[i].m_16, f); mu(b[i].m_64, f); } }
// as ._ZN11XX_00f71dd01sEf 00f71dd0
