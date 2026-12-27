// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f05fc0 { char m_bool; hkBool_00f05fc0() {} hkBool_00f05fc0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f05fc0 { int m_finishing; };
struct hkThreadMemory_00f05fc0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f05fc0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f05fc0 {  virtual ~hkBaseObject_00f05fc0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f05fc0 : hkBaseObject_00f05fc0 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f05fc0() : m_referenceCount(1) {} 
    hkReferencedObject_00f05fc0(hkFinishLoadedObjectFlag_00f05fc0) {}
    virtual ~hkReferencedObject_00f05fc0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f05fc0* b = static_cast<hkReferencedObject_00f05fc0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f05fc0* b = static_cast<hkReferencedObject_00f05fc0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f05fc0> struct hkArray_00f05fc0 { T_00f05fc0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f05fc0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f05fc0(hkFinishLoadedObjectFlag_00f05fc0) {}
  ~hkArray_00f05fc0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f05fc0), 24); }
  T_00f05fc0& operator[](int i) { return m_data[i]; } const T_00f05fc0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f05fc0* begin() { return m_data; }
  void pushBack(const T_00f05fc0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f05fc0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f05fc0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
extern const V4 g_012238c0;
void f_00f05fc0(const hkV_00f05fc0* v, int n, hkV_00f05fc0& c, hkV_00f05fc0& h) { const V4 z = {0,0,0,0}; V4 lo = spl(3.40282e+38f); c.q = z; h.q = z; V4 hi = vec_sub(z, lo); for (int i = 0; i < n; i++) { lo = vec_min(v[i].q, lo); hi = vec_max(v[i].q, hi); } if (n == 0) return; V4 t = spl(0.5f); V4 w = vec_madd(vec_sub(g_012238c0, t), lo, z); c.q = vec_madd(t, hi, w); h.q = vec_sub(hi, lo); }
// as ._Z10f_00f05fc0PK12hkV_00f05fc0iRS_S2_ 00f05fc0
