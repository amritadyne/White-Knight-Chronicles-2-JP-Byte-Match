// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca87f0 { char m_bool; hkBool_00ca87f0() {} hkBool_00ca87f0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca87f0 { int m_finishing; };
struct hkThreadMemory_00ca87f0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca87f0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca87f0 {  virtual ~hkBaseObject_00ca87f0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca87f0 : hkBaseObject_00ca87f0 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00ca87f0() { m_referenceCount = 1; } 
    hkReferencedObject_00ca87f0(hkFinishLoadedObjectFlag_00ca87f0) {}
    virtual ~hkReferencedObject_00ca87f0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca87f0* b = static_cast<hkReferencedObject_00ca87f0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca87f0* b = static_cast<hkReferencedObject_00ca87f0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca87f0> struct hkArray_00ca87f0 { T_00ca87f0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca87f0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca87f0(hkFinishLoadedObjectFlag_00ca87f0) {}
  ~hkArray_00ca87f0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca87f0), 24); }
  T_00ca87f0& operator[](int i) { return m_data[i]; } const T_00ca87f0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca87f0* begin() { return m_data; }
  void pushBack(const T_00ca87f0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca87f0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ws_00ca87f0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual int w(const void* p, int n); virtual void fl(); }; struct BW_00ca87f0 { u32 z[2]; Ws_00ca87f0* m_8; char* m_12; int m_16; int f() { int i = 0; if (m_8) { const int t = m_16; while (i < t) { const int n = m_8->w(m_12 + i, t - i); i += n; if (n == 0) return i; } m_16 = 0; } return i; } void g(); };
void BW_00ca87f0::g() { f(); if (m_8) m_8->fl(); }
// as ._ZN11BW_00ca87f01gEv 00ca87f0
