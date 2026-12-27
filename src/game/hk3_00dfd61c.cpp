// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dfd61c { char m_bool; hkBool_00dfd61c() {} hkBool_00dfd61c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dfd61c { int m_finishing; };
struct hkThreadMemory_00dfd61c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dfd61c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dfd61c { hkBaseObject_00dfd61c() { }  hkBaseObject_00dfd61c(int) {} virtual ~hkBaseObject_00dfd61c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dfd61c : hkBaseObject_00dfd61c {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dfd61c() { m_referenceCount = 1; } hkReferencedObject_00dfd61c(const hkReferencedObject_00dfd61c&) { m_referenceCount = 1; }
    hkReferencedObject_00dfd61c(hkFinishLoadedObjectFlag_00dfd61c) {}
    virtual ~hkReferencedObject_00dfd61c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dfd61c* b = static_cast<hkReferencedObject_00dfd61c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dfd61c* b = static_cast<hkReferencedObject_00dfd61c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dfd61c> struct hkArray_00dfd61c { T_00dfd61c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dfd61c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dfd61c(hkFinishLoadedObjectFlag_00dfd61c) {}
  ~hkArray_00dfd61c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dfd61c), 24); }
  T_00dfd61c& operator[](int i) { return m_data[i]; } const T_00dfd61c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dfd61c* begin() { return m_data; }
  void pushBack(const T_00dfd61c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dfd61c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dfd61c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(const float& a, const float& b, const float& c, const float& d) { union { V4 q; float r[4]; } t; t.r[3] = d; t.r[0] = a; t.r[1] = b; t.r[2] = c; q = t.q; } };
struct M3_00dfd61c { hkV_00dfd61c c[3]; hkV_00dfd61c& gc(int i) { return c[i]; } const hkV_00dfd61c& gc(int i) const { return c[i]; } const float& operator()(int r, int k) const { return c[k](r); } }; struct BM_00dfd61c { u32 z[48]; hkV_00dfd61c m_192; void s(u32 m_); void g(M3_00dfd61c& m) const; };
void BM_00dfd61c::s(u32 m_) { const M3_00dfd61c& m = *(const M3_00dfd61c*)m_; const float c = 1.0f / m(2,2); const float b = 1.0f / m(1,1); const float a = 1.0f / m(0,0); m_192.set(a, b, c, m_192(3)); }
// as ._ZN11BM_00dfd61c1sEj 00dfd61c
