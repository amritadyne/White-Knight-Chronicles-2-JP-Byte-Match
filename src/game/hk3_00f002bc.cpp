// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f002bc { char m_bool; hkBool_00f002bc() {} hkBool_00f002bc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f002bc { int m_finishing; };
struct hkThreadMemory_00f002bc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f002bc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f002bc {  virtual ~hkBaseObject_00f002bc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f002bc : hkBaseObject_00f002bc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f002bc() { m_referenceCount = 1; } 
    hkReferencedObject_00f002bc(hkFinishLoadedObjectFlag_00f002bc) {}
    virtual ~hkReferencedObject_00f002bc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f002bc* b = static_cast<hkReferencedObject_00f002bc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f002bc* b = static_cast<hkReferencedObject_00f002bc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f002bc> struct hkArray_00f002bc { T_00f002bc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f002bc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f002bc(hkFinishLoadedObjectFlag_00f002bc) {}
  ~hkArray_00f002bc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f002bc), 24); }
  T_00f002bc& operator[](int i) { return m_data[i]; } const T_00f002bc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f002bc* begin() { return m_data; }
  void pushBack(const T_00f002bc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f002bc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sm_00f002bc { int a; }; struct Ou_00f002bc { int a; }; struct Ct_00f002bc { u32 z[12]; hkBool_00f002bc m_48; u32 y[3]; int m_64; }; extern "C" void fn_00eff394(Sm_00f002bc& s, int k, const Ct_00f002bc& c, Ou_00f002bc& o);
void f_00f002bc(void*, Sm_00f002bc& s, const Ct_00f002bc& c, Ou_00f002bc& o) { if (c.m_64 == 2) { fn_00eff394(s, 0, c, o); return; } if (c.m_48) { fn_00eff394(s, 3, c, o); } }
// as ._Z10f_00f002bcPvR11Sm_00f002bcRK11Ct_00f002bcR11Ou_00f002bc 00f002bc
