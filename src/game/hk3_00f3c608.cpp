// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3c608 { char m_bool; hkBool_00f3c608() {} hkBool_00f3c608(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3c608 { int m_finishing; };
struct hkThreadMemory_00f3c608 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3c608* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3c608 {  virtual ~hkBaseObject_00f3c608() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f3c608 : hkBaseObject_00f3c608 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f3c608() { m_referenceCount = 1; } hkReferencedObject_00f3c608(const hkReferencedObject_00f3c608&) { m_referenceCount = 1; }
    hkReferencedObject_00f3c608(hkFinishLoadedObjectFlag_00f3c608) {}
    virtual ~hkReferencedObject_00f3c608() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3c608* b = static_cast<hkReferencedObject_00f3c608*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3c608* b = static_cast<hkReferencedObject_00f3c608*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3c608> struct hkArray_00f3c608 { T_00f3c608* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3c608() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3c608(hkFinishLoadedObjectFlag_00f3c608) {}
  ~hkArray_00f3c608() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3c608), 24); }
  T_00f3c608& operator[](int i) { return m_data[i]; } const T_00f3c608& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3c608* begin() { return m_data; }
  void pushBack(const T_00f3c608& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3c608)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Rf_00f3c608 { void rr() const __asm__("fn_00c922e8"); }; struct GG_00f3c608 { u32 z[8]; hkArray_00f3c608<Rf_00f3c608*> m_32; void r(); };
void GG_00f3c608::r() { hkArray_00f3c608<Rf_00f3c608*>& a = m_32; for (int i = 0; i < a.getSize(); i++) a[i]->rr(); a.m_size = 0; }
// as ._ZN11GG_00f3c6081rEv 00f3c608
