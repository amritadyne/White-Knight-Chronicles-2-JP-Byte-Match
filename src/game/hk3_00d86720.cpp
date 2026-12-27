// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d86720 { char m_bool; hkBool_00d86720() {} hkBool_00d86720(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d86720 { int m_finishing; };
struct hkThreadMemory_00d86720 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d86720* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d86720 {  virtual ~hkBaseObject_00d86720() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d86720 : hkBaseObject_00d86720 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d86720() { m_referenceCount = 1; } 
    hkReferencedObject_00d86720(hkFinishLoadedObjectFlag_00d86720) {}
    virtual ~hkReferencedObject_00d86720() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d86720* b = static_cast<hkReferencedObject_00d86720*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d86720* b = static_cast<hkReferencedObject_00d86720*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d86720> struct hkArray_00d86720 { T_00d86720* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d86720() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d86720(hkFinishLoadedObjectFlag_00d86720) {}
  ~hkArray_00d86720() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d86720), 24); }
  T_00d86720& operator[](int i) { return m_data[i]; } const T_00d86720& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d86720* begin() { return m_data; }
  void pushBack(const T_00d86720& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d86720)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ci_00d86720 { hkBool_00d86720 m_0; }; struct Sh_00d86720 : hkReferencedObject_00d86720 { virtual void o0(); virtual void o1(); virtual void o2(); virtual int cs(const Ci_00d86720& i, int n) const; }; struct Ch_00d86720 { Sh_00d86720* s; u32 f; mutable int m_8; mutable int m_12; }; struct LS_00d86720 { u32 y[6]; hkArray_00d86720<Ch_00d86720> m_24; int cs(const Ci_00d86720& i, int n) const; };
int LS_00d86720::cs(const Ci_00d86720& i, int n) const { if (i.m_0 && m_24.getSize() > 252) return -1; if (m_24.getSize() > 1022) return -1; for (int k = 0; k < m_24.getSize(); k++) { const Ch_00d86720& h = m_24[k]; h.m_8 = h.s->cs(i, 256); m_24[k].m_12 = m_24.getSize(); if (m_24[k].m_8 == -1) return -1; } return 112; }
// as ._ZNK11LS_00d867202csERK11Ci_00d86720i 00d86720
