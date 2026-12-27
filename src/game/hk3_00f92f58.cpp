// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f92f58 { char m_bool; hkBool_00f92f58() {} hkBool_00f92f58(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f92f58 { int m_finishing; };
struct hkThreadMemory_00f92f58 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f92f58* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f92f58 { hkBaseObject_00f92f58() { }  hkBaseObject_00f92f58(int) {} virtual ~hkBaseObject_00f92f58() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f92f58 : hkBaseObject_00f92f58 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f92f58() { m_referenceCount = 1; } hkReferencedObject_00f92f58(const hkReferencedObject_00f92f58&) { m_referenceCount = 1; }
    hkReferencedObject_00f92f58(hkFinishLoadedObjectFlag_00f92f58) {}
    virtual ~hkReferencedObject_00f92f58() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f92f58* b = static_cast<hkReferencedObject_00f92f58*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f92f58* b = static_cast<hkReferencedObject_00f92f58*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f92f58> struct hkArray_00f92f58 { T_00f92f58* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f92f58() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f92f58(hkFinishLoadedObjectFlag_00f92f58) {}
  ~hkArray_00f92f58() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f92f58), 24); }
  T_00f92f58& operator[](int i) { return m_data[i]; } const T_00f92f58& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f92f58* begin() { return m_data; }
  void pushBack(const T_00f92f58& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f92f58)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ck_00f92f58 { u32 m_0; int m_4; u8 m_8; void s(u32 a) { m_8 = a & 15; m_0 = a & ~15u; } }; struct WC_00f92f58 { u32 z[20]; int m_80, m_84, m_88, m_92; u32 m_96; void g(int i, Ck_00f92f58& c) const; };
void WC_00f92f58::g(int i, Ck_00f92f58& c) const { const u32* o = (const u32*)(m_96 + m_80); c.s(m_96 + m_88 + o[i]); if (m_84 - 1 == i) c.m_4 = m_92 - o[i]; else c.m_4 = o[i + 1] - o[i]; c.m_4 = (c.m_8 + (c.m_4 + 15)) & ~15; }
// as ._ZNK11WC_00f92f581gEiR11Ck_00f92f58 00f92f58
