// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e5ac20 { char m_bool; hkBool_00e5ac20() {} hkBool_00e5ac20(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e5ac20 { int m_finishing; };
struct hkThreadMemory_00e5ac20 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e5ac20* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e5ac20 {  virtual ~hkBaseObject_00e5ac20() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e5ac20 : hkBaseObject_00e5ac20 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e5ac20() { m_referenceCount = 1; } 
    hkReferencedObject_00e5ac20(hkFinishLoadedObjectFlag_00e5ac20) {}
    virtual ~hkReferencedObject_00e5ac20() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e5ac20* b = static_cast<hkReferencedObject_00e5ac20*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e5ac20* b = static_cast<hkReferencedObject_00e5ac20*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e5ac20> struct hkArray_00e5ac20 { T_00e5ac20* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e5ac20() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e5ac20(hkFinishLoadedObjectFlag_00e5ac20) {}
  ~hkArray_00e5ac20() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e5ac20), 24); }
  T_00e5ac20& operator[](int i) { return m_data[i]; } const T_00e5ac20& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e5ac20* begin() { return m_data; }
  void pushBack(const T_00e5ac20& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e5ac20)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e5ac20 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00e5ac20 { hkV_00e5ac20 c[4]; hkBool_00e5ac20 ok(float e) const __asm__("fn_00c894f0"); }; struct CD_00e5ac20 { u32 z[8]; Tf_00e5ac20 m_32, m_96; u32 x[10]; float m_200, m_204; hkBool_00e5ac20 v() const; };
hkBool_00e5ac20 CD_00e5ac20::v() const { return m_32.ok(0.001f) && m_96.ok(0.001f) && m_200 <= m_204; }
// as ._ZNK11CD_00e5ac201vEv 00e5ac20
