// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e68d28 { char m_bool; hkBool_00e68d28() {} hkBool_00e68d28(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e68d28 { int m_finishing; };
struct hkThreadMemory_00e68d28 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e68d28* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e68d28 { hkBaseObject_00e68d28() {} virtual ~hkBaseObject_00e68d28() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e68d28 : hkBaseObject_00e68d28 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e68d28() { m_referenceCount = 1; } hkReferencedObject_00e68d28(const hkReferencedObject_00e68d28&) { m_referenceCount = 1; }
    hkReferencedObject_00e68d28(hkFinishLoadedObjectFlag_00e68d28) {}
    virtual ~hkReferencedObject_00e68d28() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e68d28* b = static_cast<hkReferencedObject_00e68d28*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e68d28* b = static_cast<hkReferencedObject_00e68d28*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e68d28> struct hkArray_00e68d28 { T_00e68d28* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e68d28() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e68d28(hkFinishLoadedObjectFlag_00e68d28) {}
  ~hkArray_00e68d28() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e68d28), 24); }
  T_00e68d28& operator[](int i) { return m_data[i]; } const T_00e68d28& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e68d28* begin() { return m_data; }
  void pushBack(const T_00e68d28& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e68d28)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e68d28 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 d3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); return vec_add(vec_add(m, vec_sld(m, m, 8)), vec_sld(m, m, 4)); }union UF_00e68d28 { V4 q; float f[4]; }; struct Mt_00e68d28 { u8 z[10]; u16 m_10, m_12; u8 y[162]; float m_176; u32 x[7]; hkV_00e68d28 m_208, m_224; u32 w[3]; float m_252; u32 v[3]; float m_268; };
int f_00e68d28(void*, const char* const* p, int n, int o) { for (int i = 0; i < n; i++) { const Mt_00e68d28* m = (const Mt_00e68d28*)(*p + o); const float r = __fsel(1.0f - m->m_176, m->m_176, 1.0f); UF_00e68d28 a; a.q = d3(m->m_208.q, m->m_208.q); UF_00e68d28 b; b.q = d3(m->m_224.q, m->m_224.q); const float e = (r * r * b.f[0] + a.f[0]) * 0.25f - 0.010000001f; if ((m->m_10 & 127) > (m->m_12 & 127)) { if (m->m_252 < e) return 0; } else { if (m->m_268 < e) return 0; } p++; } return 1; }
// as ._Z10f_00e68d28PvPKPKcii 00e68d28
