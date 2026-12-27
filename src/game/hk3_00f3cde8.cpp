// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3cde8 { char m_bool; hkBool_00f3cde8() {} hkBool_00f3cde8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3cde8 { int m_finishing; };
struct hkThreadMemory_00f3cde8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3cde8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3cde8 { hkBaseObject_00f3cde8() {} virtual ~hkBaseObject_00f3cde8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f3cde8 : hkBaseObject_00f3cde8 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f3cde8() : m_referenceCount(1) {} hkReferencedObject_00f3cde8(const hkReferencedObject_00f3cde8&) { m_referenceCount = 1; }
    hkReferencedObject_00f3cde8(hkFinishLoadedObjectFlag_00f3cde8) {}
    virtual ~hkReferencedObject_00f3cde8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3cde8* b = static_cast<hkReferencedObject_00f3cde8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3cde8* b = static_cast<hkReferencedObject_00f3cde8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3cde8> struct hkArray_00f3cde8 { T_00f3cde8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3cde8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3cde8(hkFinishLoadedObjectFlag_00f3cde8) {}
  ~hkArray_00f3cde8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3cde8), 24); }
  T_00f3cde8& operator[](int i) { return m_data[i]; } const T_00f3cde8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3cde8* begin() { return m_data; }
  void pushBack(const T_00f3cde8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3cde8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f3cde8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Bd_00f3cde8 { u8 z[416]; hkV_00f3cde8 m_416; void w(float f) __asm__("fn_00df68f0"); void rr() __asm__("fn_00c922e8"); }; struct SO_00f3cde8 { u32 z[8]; hkArray_00f3cde8<Bd_00f3cde8*> m_32; Bd_00f3cde8* r(int i); void q(); }; static inline void rc(hkArray_00f3cde8<Bd_00f3cde8*>& a, int i) { a.m_size--; for (int j = i; j < a.m_size; j++) a.m_data[j] = a.m_data[j + 1]; } static inline float g3(const hkV_00f3cde8& v) { union { V4 q; float f[4]; } t; t.q = vec_splat(v.q, 3); return t.f[0]; }
Bd_00f3cde8* SO_00f3cde8::r(int i) { Bd_00f3cde8* b = m_32[i]; rc(m_32, i); b->w(g3(b->m_416) * 0.01f); b->rr(); return b; }
// as ._ZN11SO_00f3cde81rEi 00f3cde8
