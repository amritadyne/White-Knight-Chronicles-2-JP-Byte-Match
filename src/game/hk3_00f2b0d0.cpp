// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f2b0d0 { char m_bool; hkBool_00f2b0d0() {} hkBool_00f2b0d0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f2b0d0 { int m_finishing; };
struct hkThreadMemory_00f2b0d0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f2b0d0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f2b0d0 {  virtual ~hkBaseObject_00f2b0d0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f2b0d0 : hkBaseObject_00f2b0d0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f2b0d0() { m_referenceCount = 1; } 
    hkReferencedObject_00f2b0d0(hkFinishLoadedObjectFlag_00f2b0d0) {}
    virtual ~hkReferencedObject_00f2b0d0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f2b0d0* b = static_cast<hkReferencedObject_00f2b0d0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f2b0d0* b = static_cast<hkReferencedObject_00f2b0d0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f2b0d0> struct hkArray_00f2b0d0 { T_00f2b0d0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f2b0d0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f2b0d0(hkFinishLoadedObjectFlag_00f2b0d0) {}
  ~hkArray_00f2b0d0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f2b0d0), 24); }
  T_00f2b0d0& operator[](int i) { return m_data[i]; } const T_00f2b0d0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f2b0d0* begin() { return m_data; }
  void pushBack(const T_00f2b0d0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f2b0d0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Rf_00f2b0d0 { u32 z[4]; u32 m_16; }; struct DE_00f2b0d0 { u32 z[13]; hkArray_00f2b0d0<Rf_00f2b0d0*> m_52; hkBool_00f2b0d0 i(void* a, void* b) const; };
hkBool_00f2b0d0 DE_00f2b0d0::i(void* a, void* b) const { for (int i = 0; i < m_52.getSize(); i++) { void* p = &m_52[i]->m_16; if (a == p || b == p) return false; } return true; }
// as ._ZNK11DE_00f2b0d01iEPvS0_ 00f2b0d0
