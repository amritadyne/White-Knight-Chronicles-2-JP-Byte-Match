// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f04de0 { char m_bool; hkBool_00f04de0() {} hkBool_00f04de0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f04de0 { int m_finishing; };
struct hkThreadMemory_00f04de0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f04de0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f04de0 {  virtual ~hkBaseObject_00f04de0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f04de0 : hkBaseObject_00f04de0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f04de0() { m_referenceCount = 1; } 
    hkReferencedObject_00f04de0(hkFinishLoadedObjectFlag_00f04de0) {}
    virtual ~hkReferencedObject_00f04de0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f04de0* b = static_cast<hkReferencedObject_00f04de0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f04de0* b = static_cast<hkReferencedObject_00f04de0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f04de0> struct hkArray_00f04de0 { T_00f04de0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f04de0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f04de0(hkFinishLoadedObjectFlag_00f04de0) {}
  ~hkArray_00f04de0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f04de0), 24); }
  T_00f04de0& operator[](int i) { return m_data[i]; } const T_00f04de0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f04de0* begin() { return m_data; }
  void pushBack(const T_00f04de0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f04de0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct I1_00f04de0 { virtual ~I1_00f04de0() {} virtual void i1(); }; struct I2_00f04de0 { virtual ~I2_00f04de0() {} virtual void i2(); virtual void i3(); virtual void i4(); }; struct I3_00f04de0 { virtual ~I3_00f04de0() {} virtual void i5(); }; struct I4_00f04de0 { virtual ~I4_00f04de0() {} virtual void i6(); }; struct I5_00f04de0 { virtual ~I5_00f04de0() {} virtual void i7(); virtual void i8(); }; struct CF_00f04de0 : hkReferencedObject_00f04de0, I1_00f04de0, I2_00f04de0, I3_00f04de0, I4_00f04de0 { u32 m_24[6]; CF_00f04de0(hkFinishLoadedObjectFlag_00f04de0 f) : hkReferencedObject_00f04de0(f) {} virtual ~CF_00f04de0() {} virtual void i1(); virtual void i2(); virtual void i3(); virtual void i4(); virtual void i5(); virtual void i6(); }; struct GF_00f04de0 : CF_00f04de0, I5_00f04de0 { GF_00f04de0(hkFinishLoadedObjectFlag_00f04de0 f) : CF_00f04de0(f) {} virtual ~GF_00f04de0() {} virtual void i1(); virtual void i2(); virtual void i3(); virtual void i4(); virtual void i5(); virtual void i6(); virtual void i7(); virtual void i8(); };
void f_00f04de0(void* p, hkFinishLoadedObjectFlag_00f04de0 f) { new (p) GF_00f04de0(f); }
// as ._Z10f_00f04de0Pv33hkFinishLoadedObjectFlag_00f04de0 00f04de0
