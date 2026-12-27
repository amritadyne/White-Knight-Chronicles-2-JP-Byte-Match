// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f008a0 { char m_bool; hkBool_00f008a0() {} hkBool_00f008a0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f008a0 { int m_finishing; };
struct hkThreadMemory_00f008a0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f008a0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f008a0 {  virtual ~hkBaseObject_00f008a0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f008a0 : hkBaseObject_00f008a0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f008a0() { m_referenceCount = 1; } 
    hkReferencedObject_00f008a0(hkFinishLoadedObjectFlag_00f008a0) {}
    virtual ~hkReferencedObject_00f008a0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f008a0* b = static_cast<hkReferencedObject_00f008a0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f008a0* b = static_cast<hkReferencedObject_00f008a0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f008a0> struct hkArray_00f008a0 { T_00f008a0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f008a0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f008a0(hkFinishLoadedObjectFlag_00f008a0) {}
  ~hkArray_00f008a0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f008a0), 24); }
  T_00f008a0& operator[](int i) { return m_data[i]; } const T_00f008a0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f008a0* begin() { return m_data; }
  void pushBack(const T_00f008a0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f008a0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f008a0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 d3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); return vec_add(vec_add(m, vec_sld(m, m, 8)), vec_sld(m, m, 4)); }struct Ci_00f008a0; struct Co_00f008a0 { hkV_00f008a0 m_0; }; struct Cx_00f008a0 { void c(int s, const Ci_00f008a0& i, Co_00f008a0& o) __asm__("fn_00eff394"); }; struct Ci_00f008a0 { u32 z[2]; hkBool_00f008a0 m_8; u8 y[7]; hkV_00f008a0 m_16; u32 x[4]; hkBool_00f008a0 m_48; u8 w[15]; int m_64; u32 v[35]; hkV_00f008a0 m_208; }; struct SG_00f008a0 { u32 z[5]; hkBool_00f008a0 m_20; void u(Cx_00f008a0& c, const Ci_00f008a0& i, u32 o_); };
void SG_00f008a0::u(Cx_00f008a0& c, const Ci_00f008a0& i, u32 o_) { Co_00f008a0& o = *(Co_00f008a0*)o_; if (i.m_8) { c.c(1, i, o); return; } if (i.m_48) { c.c(3, i, o); return; } if (i.m_64 == 2) return; if (m_20) { const hkV_00f008a0& n = i.m_16; V4 d = vec_splat(d3(i.m_208.q, n.q), 0); o.m_0.q = vec_nmsub(n.q, d, o.m_0.q); } c.c(2, i, o); }
// as ._ZN11SG_00f008a01uER11Cx_00f008a0RK11Ci_00f008a0j 00f008a0
