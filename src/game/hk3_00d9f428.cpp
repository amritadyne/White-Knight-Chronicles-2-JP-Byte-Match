// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d9f428 { char m_bool; hkBool_00d9f428() {} hkBool_00d9f428(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d9f428 { int m_finishing; };
struct hkThreadMemory_00d9f428 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d9f428* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d9f428 {  virtual ~hkBaseObject_00d9f428() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d9f428 : hkBaseObject_00d9f428 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d9f428() { m_referenceCount = 1; } 
    hkReferencedObject_00d9f428(hkFinishLoadedObjectFlag_00d9f428) {}
    virtual ~hkReferencedObject_00d9f428() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d9f428* b = static_cast<hkReferencedObject_00d9f428*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d9f428* b = static_cast<hkReferencedObject_00d9f428*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d9f428> struct hkArray_00d9f428 { T_00d9f428* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d9f428() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d9f428(hkFinishLoadedObjectFlag_00d9f428) {}
  ~hkArray_00d9f428() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d9f428), 24); }
  T_00d9f428& operator[](int i) { return m_data[i]; } const T_00d9f428& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d9f428* begin() { return m_data; }
  void pushBack(const T_00d9f428& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d9f428)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d9f428 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Aa_00d9f428 { hkV_00d9f428 a, b; }; extern const __vector unsigned int g_012187b0;
void f_00d9f428(const float* p, int n, int s, Aa_00d9f428& o) { hkV_00d9f428 lo; lo(0) = p[0]; lo(1) = p[1]; lo(2) = p[2]; V4 hi = lo.q; for (int i = 1; i < n; i++) { p = (const float*)((const char*)p + s); hkV_00d9f428 v; v(0) = p[0]; v(1) = p[1]; v(2) = p[2]; lo.q = vec_min(lo.q, v.q); hi = vec_max(hi, v.q); } const V4 z = {0,0,0,0}; V4 x = vec_sel(hi, z, g_012187b0); V4 y = vec_sel(lo.q, z, g_012187b0); o.b.q = x; o.a.q = y; }
// as ._Z10f_00d9f428PKfiiR11Aa_00d9f428 00d9f428
