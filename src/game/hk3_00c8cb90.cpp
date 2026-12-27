// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c8cb90 { char m_bool; hkBool_00c8cb90() {} hkBool_00c8cb90(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c8cb90 { int m_finishing; };
struct hkThreadMemory_00c8cb90 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c8cb90* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c8cb90 {  virtual ~hkBaseObject_00c8cb90() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c8cb90 : hkBaseObject_00c8cb90 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c8cb90() { m_referenceCount = 1; } 
    hkReferencedObject_00c8cb90(hkFinishLoadedObjectFlag_00c8cb90) {}
    virtual ~hkReferencedObject_00c8cb90() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c8cb90* b = static_cast<hkReferencedObject_00c8cb90*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c8cb90* b = static_cast<hkReferencedObject_00c8cb90*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c8cb90> struct hkArray_00c8cb90 { T_00c8cb90* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c8cb90() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c8cb90(hkFinishLoadedObjectFlag_00c8cb90) {}
  ~hkArray_00c8cb90() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c8cb90), 24); }
  T_00c8cb90& operator[](int i) { return m_data[i]; } const T_00c8cb90& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c8cb90* begin() { return m_data; }
  void pushBack(const T_00c8cb90& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c8cb90)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" float fn_00c8c9e0(float); static inline float A(float x) { return x * (x * (x * (x * (x * (x * -0.000318727834f) + 0.0158496834f)) - 0.308424175f)) + 0.99999994f; } static inline float B(float x) { return x * (x * (x * (x * (x * (x * (x * -3.59504375e-05f) + 0.00249000103f)) - 0.0807454363f)) + 0.785398185f); } 
float f_00c8cb90(float x) { union { float f; int i; } u; u.f = x; if (u.i < 0) return fn_00c8c9e0(-x); const float t = x * 1.27323949f; const int n = (int)t; float r = t - (float)n; if (n & 1) r = 1.0f - r; if ((n + 1) & 2) r = B(r); else r = A(r); if (((n + 2) & 7) > 3) r = -r; return r; }
// as ._Z10f_00c8cb90f 00c8cb90
