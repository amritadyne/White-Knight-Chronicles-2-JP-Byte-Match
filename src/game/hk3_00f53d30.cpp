// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f53d30 { char m_bool; hkBool_00f53d30() {} hkBool_00f53d30(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f53d30 { int m_finishing; };
struct hkThreadMemory_00f53d30 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f53d30* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f53d30 {  virtual ~hkBaseObject_00f53d30() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f53d30 : hkBaseObject_00f53d30 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f53d30() { m_referenceCount = 1; } 
    hkReferencedObject_00f53d30(hkFinishLoadedObjectFlag_00f53d30) {}
    virtual ~hkReferencedObject_00f53d30() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f53d30* b = static_cast<hkReferencedObject_00f53d30*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f53d30* b = static_cast<hkReferencedObject_00f53d30*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f53d30> struct hkArray_00f53d30 { T_00f53d30* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f53d30() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f53d30(hkFinishLoadedObjectFlag_00f53d30) {}
  ~hkArray_00f53d30() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f53d30), 24); }
  T_00f53d30& operator[](int i) { return m_data[i]; } const T_00f53d30& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f53d30* begin() { return m_data; }
  void pushBack(const T_00f53d30& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f53d30)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct In_00f53d30 { u32 z[4]; hkBool_00f53d30 m_16; }; struct Ou_00f53d30 { float a, b, c; hkBool_00f53d30 d, e; }; struct DI_00f53d30 : hkReferencedObject_00f53d30 { virtual void ci(float dt, const void* v, u32 i_, Ou_00f53d30& o); virtual float c0(float dt, const void* v, const void* i, Ou_00f53d30& o); virtual float c1(float dt, const void* v, const void* i, Ou_00f53d30& o); virtual hkBool_00f53d30 c2(float dt, const void* v, const void* i, Ou_00f53d30& o); virtual float c3(float dt, const void* v, const void* i, Ou_00f53d30& o); };
void DI_00f53d30::ci(float dt, const void* v, u32 i_, Ou_00f53d30& o) { const In_00f53d30* i = (const In_00f53d30*)i_; o.a = c0(dt, v, (const In_00f53d30*)(const void*)i, o); o.b = c1(dt, v, (const In_00f53d30*)(const void*)i, o); o.c = c3(dt, v, (const In_00f53d30*)(const void*)i, o); o.d = i->m_16; o.e = c2(dt, v, (const In_00f53d30*)(const void*)i, o); }
// as ._ZN11DI_00f53d302ciEfPKvjR11Ou_00f53d30 00f53d30
