// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c8e314 { char m_bool; hkBool_00c8e314() {} hkBool_00c8e314(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c8e314 { int m_finishing; };
struct hkThreadMemory_00c8e314 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c8e314* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c8e314 {  virtual ~hkBaseObject_00c8e314() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c8e314 : hkBaseObject_00c8e314 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c8e314() : m_referenceCount(1) {} hkReferencedObject_00c8e314(const hkReferencedObject_00c8e314&) { m_referenceCount = 1; }
    hkReferencedObject_00c8e314(hkFinishLoadedObjectFlag_00c8e314) {}
    virtual ~hkReferencedObject_00c8e314() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c8e314* b = static_cast<hkReferencedObject_00c8e314*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c8e314* b = static_cast<hkReferencedObject_00c8e314*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c8e314> struct hkArray_00c8e314 { T_00c8e314* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c8e314() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c8e314(hkFinishLoadedObjectFlag_00c8e314) {}
  ~hkArray_00c8e314() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c8e314), 24); }
  T_00c8e314& operator[](int i) { return m_data[i]; } const T_00c8e314& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c8e314* begin() { return m_data; }
  void pushBack(const T_00c8e314& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c8e314)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00c8e314 { hkBool_00c8e314 n(float e) const; V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline bool fi(const float& f) { return ((*(const int*)&f) & 0x7f800000) != 0x7f800000; } static inline float d3(V4 a) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, a, z); V4 s = vec_add(m, vec_sld(m, m, 8)); s = vec_add(s, vec_sld(m, m, 4)); union { V4 q; float r[4]; } u; u.q = s; return u.r[0]; }
hkBool_00c8e314 hkV_00c8e314::n(float e) const { const hkV_00c8e314& v = *this; for (int i = 0; i < 3; i++) if (!fi(v(i))) return false; return __builtin_fabsf(d3(q) - 1.0f) < e; }
// as ._ZNK12hkV_00c8e3141nEf 00c8e314
