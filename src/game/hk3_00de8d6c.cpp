// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de8d6c { char m_bool; hkBool_00de8d6c() {} hkBool_00de8d6c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de8d6c { int m_finishing; };
struct hkThreadMemory_00de8d6c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de8d6c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de8d6c { hkBaseObject_00de8d6c() {} virtual ~hkBaseObject_00de8d6c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00de8d6c : hkBaseObject_00de8d6c {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00de8d6c() : m_referenceCount(1) {} hkReferencedObject_00de8d6c(const hkReferencedObject_00de8d6c&) { m_referenceCount = 1; }
    hkReferencedObject_00de8d6c(hkFinishLoadedObjectFlag_00de8d6c) {}
    virtual ~hkReferencedObject_00de8d6c() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de8d6c* b = static_cast<hkReferencedObject_00de8d6c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de8d6c* b = static_cast<hkReferencedObject_00de8d6c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de8d6c> struct hkArray_00de8d6c { T_00de8d6c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de8d6c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de8d6c(hkFinishLoadedObjectFlag_00de8d6c) {}
  ~hkArray_00de8d6c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de8d6c), 24); }
  T_00de8d6c& operator[](int i) { return m_data[i]; } const T_00de8d6c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de8d6c* begin() { return m_data; }
  void pushBack(const T_00de8d6c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de8d6c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ky8_00de8d6c { u8 a, b; u16 k; u32 z; }; struct GA_00de8d6c { u8 z[50]; u8 n; u8 y; Ky8_00de8d6c e[4]; void r(u16 k); };
void GA_00de8d6c::r(u16 k) { const int m = n; for (int i = 0; i < m; i++) { Ky8_00de8d6c& x = e[i]; if (x.k == k) { x.a = 0; x.b = 0; return; } } }
// as ._ZN11GA_00de8d6c1rEt 00de8d6c
