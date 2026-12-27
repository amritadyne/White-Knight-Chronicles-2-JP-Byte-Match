// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00caa758 { char m_bool; hkBool_00caa758() {} hkBool_00caa758(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00caa758 { int m_finishing; };
struct hkThreadMemory_00caa758 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00caa758* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00caa758 {  virtual ~hkBaseObject_00caa758() {} virtual void __first_virtual(); };
struct hkReferencedObject_00caa758 : hkBaseObject_00caa758 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00caa758() { m_referenceCount = 1; } 
    hkReferencedObject_00caa758(hkFinishLoadedObjectFlag_00caa758) {}
    virtual ~hkReferencedObject_00caa758() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00caa758* b = static_cast<hkReferencedObject_00caa758*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00caa758* b = static_cast<hkReferencedObject_00caa758*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00caa758> struct hkArray_00caa758 { T_00caa758* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00caa758() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00caa758(hkFinishLoadedObjectFlag_00caa758) {}
  ~hkArray_00caa758() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00caa758), 24); }
  T_00caa758& operator[](int i) { return m_data[i]; } const T_00caa758& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00caa758* begin() { return m_data; }
  void pushBack(const T_00caa758& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00caa758)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct FP_00caa758 { u32 a, b; }; struct JP_00caa758; typedef void* (*Fn)(JP_00caa758*, void*, const u8*); struct It_00caa758 { FP_00caa758 a; Fn p, q; }; struct JP_00caa758 { char z[520]; It_00caa758 m_t[8]; void* p(void* a, const u8* j); };
void* JP_00caa758::p(void* a, const u8* j) { return m_t[j[1]].p(this, a, j); }
// as ._ZN11JP_00caa7581pEPvPKh 00caa758
