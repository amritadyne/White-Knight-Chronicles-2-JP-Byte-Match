// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c8e268 { char m_bool; hkBool_00c8e268() {} hkBool_00c8e268(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c8e268 { int m_finishing; };
struct hkThreadMemory_00c8e268 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c8e268* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c8e268 { hkBaseObject_00c8e268() {} virtual ~hkBaseObject_00c8e268() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c8e268 : hkBaseObject_00c8e268 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00c8e268() { m_referenceCount = 1; } 
    hkReferencedObject_00c8e268(hkFinishLoadedObjectFlag_00c8e268) {}
    virtual ~hkReferencedObject_00c8e268() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c8e268* b = static_cast<hkReferencedObject_00c8e268*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c8e268* b = static_cast<hkReferencedObject_00c8e268*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c8e268> struct hkArray_00c8e268 { T_00c8e268* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c8e268() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c8e268(hkFinishLoadedObjectFlag_00c8e268) {}
  ~hkArray_00c8e268() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c8e268), 24); }
  T_00c8e268& operator[](int i) { return m_data[i]; } const T_00c8e268& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c8e268* begin() { return m_data; }
  void pushBack(const T_00c8e268& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c8e268)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00c8e268 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern "C" double fabs(double); static inline bool okf(int f) { return (f & 0x7f800000) != 0x7f800000; } struct Qt_00c8e268 { hkV_00c8e268 v;  hkBool_00c8e268 ok(float e) const; float l4() const { const V4 z = {0,0,0,0}; V4 m = vec_madd(v.q, v.q, z); m = vec_add(m, vec_sld(m, m, 8)); m = vec_add(m, vec_sld(m, m, 4)); union { V4 q; float f[4]; } r; r.q = m; return r.f[0]; } };
hkBool_00c8e268 Qt_00c8e268::ok(float e) const { const int* p = (const int*)&v; for (int i = 0; i < 4; i++) if (!okf(p[i])) return false; return __builtin_fabsf(l4() - 1.0f) < e; }
// as ._ZNK11Qt_00c8e2682okEf 00c8e268
