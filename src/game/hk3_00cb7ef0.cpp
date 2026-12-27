// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb7ef0 { char m_bool; hkBool_00cb7ef0() {} hkBool_00cb7ef0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb7ef0 { int m_finishing; };
struct hkThreadMemory_00cb7ef0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb7ef0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb7ef0 {  virtual ~hkBaseObject_00cb7ef0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb7ef0 : hkBaseObject_00cb7ef0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cb7ef0() { m_referenceCount = 1; } 
    hkReferencedObject_00cb7ef0(hkFinishLoadedObjectFlag_00cb7ef0) {}
    virtual ~hkReferencedObject_00cb7ef0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb7ef0* b = static_cast<hkReferencedObject_00cb7ef0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb7ef0* b = static_cast<hkReferencedObject_00cb7ef0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb7ef0> struct hkArray_00cb7ef0 { T_00cb7ef0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb7ef0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb7ef0(hkFinishLoadedObjectFlag_00cb7ef0) {}
  ~hkArray_00cb7ef0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb7ef0), 24); }
  T_00cb7ef0& operator[](int i) { return m_data[i]; } const T_00cb7ef0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb7ef0* begin() { return m_data; }
  void pushBack(const T_00cb7ef0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb7ef0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Dm_00cb7ef0; struct Mp_00cb7ef0 { struct E_00cb7ef0 { int k, v; }; E_00cb7ef0* m_e; int m_n; int m_h; Dm_00cb7ef0* it() const; Dm_00cb7ef0* nx(Dm_00cb7ef0* i) const; void clr(); };
Dm_00cb7ef0* Mp_00cb7ef0::it() const { const int h = m_h; int i = 0; for (; i <= h; ++i) { if (m_e[i].k != -1) break; } return (Dm_00cb7ef0*)i; }
// as ._ZNK11Mp_00cb7ef02itEv 00cb7ef0
