// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f8c2b8_00f8c2b8 { char m_bool; hkBool_00f8c2b8_00f8c2b8() {} hkBool_00f8c2b8_00f8c2b8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f8c2b8_00f8c2b8 { int m_finishing; };
struct hkThreadMemory_00f8c2b8_00f8c2b8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f8c2b8_00f8c2b8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f8c2b8_00f8c2b8 { hkBaseObject_00f8c2b8_00f8c2b8() {} virtual ~hkBaseObject_00f8c2b8_00f8c2b8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f8c2b8_00f8c2b8 : hkBaseObject_00f8c2b8_00f8c2b8 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f8c2b8_00f8c2b8() { m_referenceCount = 1; } 
    hkReferencedObject_00f8c2b8_00f8c2b8(hkFinishLoadedObjectFlag_00f8c2b8_00f8c2b8) {}
    virtual ~hkReferencedObject_00f8c2b8_00f8c2b8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f8c2b8_00f8c2b8* b = static_cast<hkReferencedObject_00f8c2b8_00f8c2b8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f8c2b8_00f8c2b8* b = static_cast<hkReferencedObject_00f8c2b8_00f8c2b8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f8c2b8_00f8c2b8> struct hkArray_00f8c2b8_00f8c2b8 { T_00f8c2b8_00f8c2b8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f8c2b8_00f8c2b8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f8c2b8_00f8c2b8(hkFinishLoadedObjectFlag_00f8c2b8_00f8c2b8) {}
  ~hkArray_00f8c2b8_00f8c2b8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f8c2b8_00f8c2b8), 24); }
  T_00f8c2b8_00f8c2b8& operator[](int i) { return m_data[i]; } const T_00f8c2b8_00f8c2b8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f8c2b8_00f8c2b8* begin() { return m_data; }
  void pushBack(const T_00f8c2b8_00f8c2b8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f8c2b8_00f8c2b8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Co_00f8c2b8_00f8c2b8 { u32 z[7]; u32 m_28, m_32, m_36, m_40; };
void f_00f8c2b8(const u16* p, const u16* q, u32 n, u32 m2, Co_00f8c2b8_00f8c2b8& c) { c.m_28 = 0; c.m_32 = 0; c.m_36 = 0; for (u32 i = 0; i < n; i++) { const u32 m = p[i] >> 6; c.m_28 += m & 1; c.m_28 += (m >> 1) & 1; c.m_28 += (m >> 2) & 1; c.m_32 += (m >> 3) & 1; c.m_32 += (m >> 4) & 1; c.m_32 += (m >> 5) & 1; c.m_32 += (m >> 6) & 1; c.m_36 += (m >> 7) & 1; c.m_36 += (m >> 8) & 1; c.m_36 += (m >> 9) & 1; } c.m_40 = 0; for (u32 i = 0; i < m2; i++) { if (q[i] == 0) c.m_40++; } }
// as ._Z10f_00f8c2b8PKtS0_jjR20Co_00f8c2b8_00f8c2b8 00f8c2b8
