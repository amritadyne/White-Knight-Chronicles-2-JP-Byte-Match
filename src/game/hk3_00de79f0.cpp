// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de79f0 { char m_bool; hkBool_00de79f0() {} hkBool_00de79f0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de79f0 { int m_finishing; };
struct hkThreadMemory_00de79f0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de79f0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de79f0 {  virtual ~hkBaseObject_00de79f0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de79f0 : hkBaseObject_00de79f0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de79f0() { m_referenceCount = 1; } 
    hkReferencedObject_00de79f0(hkFinishLoadedObjectFlag_00de79f0) {}
    virtual ~hkReferencedObject_00de79f0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de79f0* b = static_cast<hkReferencedObject_00de79f0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de79f0* b = static_cast<hkReferencedObject_00de79f0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de79f0> struct hkArray_00de79f0 { T_00de79f0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de79f0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de79f0(hkFinishLoadedObjectFlag_00de79f0) {}
  ~hkArray_00de79f0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de79f0), 24); }
  T_00de79f0& operator[](int i) { return m_data[i]; } const T_00de79f0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de79f0* begin() { return m_data; }
  void pushBack(const T_00de79f0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de79f0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00de79f0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00de79f0 { hkV_00de79f0 c[4]; }; struct Shp_00de79f0 { u32 z[4]; float m_16; }; struct Cd_00de79f0 { const Shp_00de79f0* m_0; u32 m_4; const Tf_00de79f0* m_8; }; struct Ca_00de79f0; extern "C" { void fn_00c89c3c(Tf_00de79f0& t, const Tf_00de79f0& a, const Tf_00de79f0& b); void fn_00ea1280(const Ca_00de79f0& c, const Shp_00de79f0* a, const Shp_00de79f0* b, const Tf_00de79f0& t, hkV_00de79f0& v); } static inline void rt(hkV_00de79f0& o, const Tf_00de79f0& t, const hkV_00de79f0& v) { const V4 z = {0,0,0,0}; V4 a = vec_madd(vec_splat(v.q, 0), t.c[0].q, z); a = vec_madd(vec_splat(v.q, 1), t.c[1].q, a); o.q = vec_madd(vec_splat(v.q, 2), t.c[2].q, a); }
void f_00de79f0(const Cd_00de79f0& a, const Cd_00de79f0& b, void*, const Ca_00de79f0& c, hkV_00de79f0& o) { const Shp_00de79f0* p = a.m_0; const Shp_00de79f0* q = b.m_0; Tf_00de79f0 t; hkV_00de79f0 v; fn_00c89c3c(t, *a.m_8, *b.m_8); fn_00ea1280(c, p, q, t, v); rt(o, *a.m_8, v); o(3) = v(3) - p->m_16 - q->m_16; }
// as ._Z10f_00de79f0RK11Cd_00de79f0S1_PvRK11Ca_00de79f0R12hkV_00de79f0 00de79f0
