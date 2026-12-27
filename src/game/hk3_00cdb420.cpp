// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdb420 { char m_bool; hkBool_00cdb420() {} hkBool_00cdb420(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdb420 { int m_finishing; };
struct hkThreadMemory_00cdb420 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdb420* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdb420 {  virtual ~hkBaseObject_00cdb420() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdb420 : hkBaseObject_00cdb420 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cdb420() { m_referenceCount = 1; } 
    hkReferencedObject_00cdb420(hkFinishLoadedObjectFlag_00cdb420) {}
    virtual ~hkReferencedObject_00cdb420() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdb420* b = static_cast<hkReferencedObject_00cdb420*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdb420* b = static_cast<hkReferencedObject_00cdb420*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdb420> struct hkArray_00cdb420 { T_00cdb420* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdb420() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdb420(hkFinishLoadedObjectFlag_00cdb420) {}
  ~hkArray_00cdb420() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdb420), 24); }
  T_00cdb420& operator[](int i) { return m_data[i]; } const T_00cdb420& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdb420* begin() { return m_data; }
  void pushBack(const T_00cdb420& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdb420)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct M3_00cdb420 { int g(const void* k, u32 d) const __asm__("fn_00cb88d8"); void in(const void* k, u32 v) __asm__("fn_00cb92e4"); }; struct Lk_00cdb420 { void** p; int nx; }; struct BR_00cdb420 { u32 z[5]; hkArray_00cdb420<Lk_00cdb420> m_20; M3_00cdb420 m_32; void s(const void* k, void* p); };
void BR_00cdb420::s(const void* k, void* p) { hkArray_00cdb420<Lk_00cdb420>& a = m_20; int r = m_32.g(k, (u32)-1); if (p) m_32.in(p, r); while (r != -1) { *a[r].p = p; r = a[r].nx; } }
// as ._ZN11BR_00cdb4201sEPKvPv 00cdb420
