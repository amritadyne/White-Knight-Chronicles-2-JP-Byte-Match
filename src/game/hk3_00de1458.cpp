// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de1458 { char m_bool; hkBool_00de1458() {} hkBool_00de1458(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de1458 { int m_finishing; };
struct hkThreadMemory_00de1458 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de1458* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de1458 { hkBaseObject_00de1458() { }  hkBaseObject_00de1458(int) {} virtual ~hkBaseObject_00de1458() ; virtual void __first_virtual(); };
struct hkReferencedObject_00de1458 : hkBaseObject_00de1458 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de1458() { m_referenceCount = 1; } hkReferencedObject_00de1458(const hkReferencedObject_00de1458&) { m_referenceCount = 1; }
    hkReferencedObject_00de1458(hkFinishLoadedObjectFlag_00de1458) {}
    virtual ~hkReferencedObject_00de1458() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de1458* b = static_cast<hkReferencedObject_00de1458*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de1458* b = static_cast<hkReferencedObject_00de1458*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de1458> struct hkArray_00de1458 { T_00de1458* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de1458() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de1458(hkFinishLoadedObjectFlag_00de1458) {}
  ~hkArray_00de1458() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de1458), 24); }
  T_00de1458& operator[](int i) { return m_data[i]; } const T_00de1458& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de1458* begin() { return m_data; }
  void pushBack(const T_00de1458& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de1458)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00de1458 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Sp_00de1458 { const hkV_00de1458* s; int n; }; struct PS_00de1458 { u32 z[4]; hkV_00de1458 m_16; const hkV_00de1458& g() const { return m_16; } void c(const Sp_00de1458& s, hkV_00de1458* o) const; }; static inline float d4(const hkV_00de1458& a_, V4 b) { const V4 a = a_.q; const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); s = vec_add(s, vec_sld(m, m, 4)); s = vec_add(s, vec_splat(a, 3)); union { V4 q; float r[4]; } u; u.q = s; return u.r[0]; }
void PS_00de1458::c(const Sp_00de1458& s, hkV_00de1458* o) const { const hkV_00de1458* p = s.s; if (s.n > 0) { const hkV_00de1458* q = &m_16; int i = s.n; do { *o = *q; (*o)(3) = d4(*q, p->q) - (*p)(3); o++; p++; } while (--i); } }
// as ._ZNK11PS_00de14581cERK11Sp_00de1458P12hkV_00de1458 00de1458
