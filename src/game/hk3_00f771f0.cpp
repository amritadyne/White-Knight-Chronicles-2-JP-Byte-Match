// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f771f0 { char m_bool; hkBool_00f771f0() {} hkBool_00f771f0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f771f0 { int m_finishing; };
struct hkThreadMemory_00f771f0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f771f0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f771f0 {  virtual ~hkBaseObject_00f771f0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f771f0 : hkBaseObject_00f771f0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f771f0() { m_referenceCount = 1; } 
    hkReferencedObject_00f771f0(hkFinishLoadedObjectFlag_00f771f0) {}
    virtual ~hkReferencedObject_00f771f0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f771f0* b = static_cast<hkReferencedObject_00f771f0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f771f0* b = static_cast<hkReferencedObject_00f771f0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f771f0> struct hkArray_00f771f0 { T_00f771f0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f771f0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f771f0(hkFinishLoadedObjectFlag_00f771f0) {}
  ~hkArray_00f771f0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f771f0), 24); }
  T_00f771f0& operator[](int i) { return m_data[i]; } const T_00f771f0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f771f0* begin() { return m_data; }
  void pushBack(const T_00f771f0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f771f0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Bn_00f771f0 { u32 l; }; struct Sk_00f771f0 { u32 z[4]; int n; }; struct SM_00f771f0 { const Sk_00f771f0* m_0; u32 z[6]; u32* m_28; u32 y[2]; u8 m_40, m_41; bool h1(int i) const { return (m_28[i] & 1) != 0; } bool h2(int i) const { return (m_28[i] & 2) != 0; } u32 g(int i) const { return m_28[i]; } hkBool_00f771f0 ok() const; }; typedef SM_00f771f0 Sm;
hkBool_00f771f0 SM_00f771f0::ok() const { const int n = m_0->n; for (int i = 0; i < n; i++) { const Sm& s = *(const Sm*)this; if (s.g(i) & 1 && s.g(i) & 2) return false; } if (m_41) for (int i = 0; i < n; i++) if (m_28[i] & 1) return false; if (m_40) for (int i = 0; i < n; i++) if (m_28[i] & 2) return false; return true; }
// as ._ZNK11SM_00f771f02okEv 00f771f0
