// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d10f20 { char m_bool; hkBool_00d10f20() {} hkBool_00d10f20(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d10f20 { int m_finishing; };
struct hkThreadMemory_00d10f20 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d10f20* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d10f20 {  virtual ~hkBaseObject_00d10f20() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d10f20 : hkBaseObject_00d10f20 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d10f20() { m_referenceCount = 1; } 
    hkReferencedObject_00d10f20(hkFinishLoadedObjectFlag_00d10f20) {}
    virtual ~hkReferencedObject_00d10f20() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d10f20* b = static_cast<hkReferencedObject_00d10f20*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d10f20* b = static_cast<hkReferencedObject_00d10f20*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d10f20> struct hkArray_00d10f20 { T_00d10f20* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d10f20() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d10f20(hkFinishLoadedObjectFlag_00d10f20) {}
  ~hkArray_00d10f20() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d10f20), 24); }
  T_00d10f20& operator[](int i) { return m_data[i]; } const T_00d10f20& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d10f20* begin() { return m_data; }
  void pushBack(const T_00d10f20& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d10f20)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pr_00d10f20 { void* a; void* k; }; struct Re_00d10f20 { u32 z[22]; hkArray_00d10f20<Pr_00d10f20> m_88; void r(void* k); };
void Re_00d10f20::r(void* k) { for (int i = m_88.getSize() - 1; i >= 0; i--) { if (m_88[i].k == k) { m_88.removeAt(i); return; } } }
// as ._ZN11Re_00d10f201rEPv 00d10f20
