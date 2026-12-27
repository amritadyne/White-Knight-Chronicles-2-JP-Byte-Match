// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d865e4 { char m_bool; hkBool_00d865e4() {} hkBool_00d865e4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d865e4 { int m_finishing; };
struct hkThreadMemory_00d865e4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d865e4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d865e4 {  virtual ~hkBaseObject_00d865e4() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d865e4 : hkBaseObject_00d865e4 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00d865e4() : m_referenceCount(1) {} hkReferencedObject_00d865e4(const hkReferencedObject_00d865e4&) { m_referenceCount = 1; }
    hkReferencedObject_00d865e4(hkFinishLoadedObjectFlag_00d865e4) {}
    virtual ~hkReferencedObject_00d865e4() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d865e4* b = static_cast<hkReferencedObject_00d865e4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d865e4* b = static_cast<hkReferencedObject_00d865e4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d865e4> struct hkArray_00d865e4 { T_00d865e4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d865e4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d865e4(hkFinishLoadedObjectFlag_00d865e4) {}
  ~hkArray_00d865e4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d865e4), 24); }
  T_00d865e4& operator[](int i) { return m_data[i]; } const T_00d865e4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d865e4* begin() { return m_data; }
  void pushBack(const T_00d865e4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d865e4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct LS_00d865e4 { u32 z[7]; int m_28; u32 y[12]; u32 m_80[8]; bool en(u32 i) const { if ((u32)i >= 256) return true; return (m_80[(u32)i >> 5] & (1 << (i & 31))) != 0; } u32 n(u32 k) const { const int m = m_28; for (int i = k; m > i; i++) { if (en(i)) return i; } return 0xffffffff; } u32 h(u32 k) const; };
u32 LS_00d865e4::h(u32 k) const { return n(k + 1); }
// as ._ZNK11LS_00d865e41hEj 00d865e4
