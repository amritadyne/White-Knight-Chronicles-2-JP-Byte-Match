// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00eb771c { char m_bool; hkBool_00eb771c() {} hkBool_00eb771c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00eb771c { int m_finishing; };
struct hkThreadMemory_00eb771c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00eb771c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00eb771c {  virtual ~hkBaseObject_00eb771c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00eb771c : hkBaseObject_00eb771c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00eb771c() { m_referenceCount = 1; } 
    hkReferencedObject_00eb771c(hkFinishLoadedObjectFlag_00eb771c) {}
    virtual ~hkReferencedObject_00eb771c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00eb771c* b = static_cast<hkReferencedObject_00eb771c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00eb771c* b = static_cast<hkReferencedObject_00eb771c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00eb771c> struct hkArray_00eb771c { T_00eb771c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00eb771c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00eb771c(hkFinishLoadedObjectFlag_00eb771c) {}
  ~hkArray_00eb771c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00eb771c), 24); }
  T_00eb771c& operator[](int i) { return m_data[i]; } const T_00eb771c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00eb771c* begin() { return m_data; }
  void pushBack(const T_00eb771c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00eb771c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00eb771c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tr_00eb771c { hkV_00eb771c a, b, c; }; struct EB_00eb771c { u32 z[36]; hkV_00eb771c* m_144; u32 y[3]; hkV_00eb771c* m_160; u32 x[3]; hkV_00eb771c* m_176; u32 w[3]; int m_192; void add(const Tr_00eb771c& t); };
void EB_00eb771c::add(const Tr_00eb771c& t) { int& n = m_192; int i = n; m_176[i] = t.a; m_144[i] = t.b; m_160[i] = t.c; n = i + 1; }
// as ._ZN11EB_00eb771c3addERK11Tr_00eb771c 00eb771c
