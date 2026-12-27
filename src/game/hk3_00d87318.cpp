// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d87318 { char m_bool; hkBool_00d87318() {} hkBool_00d87318(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d87318 { int m_finishing; };
struct hkThreadMemory_00d87318 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d87318* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d87318 {  virtual ~hkBaseObject_00d87318() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d87318 : hkBaseObject_00d87318 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00d87318() : m_referenceCount(1) {} hkReferencedObject_00d87318(const hkReferencedObject_00d87318&) { m_referenceCount = 1; }
    hkReferencedObject_00d87318(hkFinishLoadedObjectFlag_00d87318) {}
    virtual ~hkReferencedObject_00d87318() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d87318* b = static_cast<hkReferencedObject_00d87318*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d87318* b = static_cast<hkReferencedObject_00d87318*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d87318> struct hkArray_00d87318 { T_00d87318* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d87318() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d87318(hkFinishLoadedObjectFlag_00d87318) {}
  ~hkArray_00d87318() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d87318), 24); }
  T_00d87318& operator[](int i) { return m_data[i]; } const T_00d87318& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d87318* begin() { return m_data; }
  void pushBack(const T_00d87318& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d87318)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct LS_00d87318 { u32 z[7]; int m_28; u32 y[12]; u32 m_80[8]; bool en(int i) const { if ((u32)i < 256) return (m_80[(u32)i >> 5] & (1 << (i & 31))) != 0; return true; } u32 g() const; u32 h(u32 k) const; };
u32 LS_00d87318::g() const { const int n = m_28; for (int i = 0; n > i; i++) { if (en(i)) return i; } return 0xffffffff; }
// as ._ZNK11LS_00d873181gEv 00d87318
