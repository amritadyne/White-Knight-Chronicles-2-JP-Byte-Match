// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d8e974 { char m_bool; hkBool_00d8e974() {} hkBool_00d8e974(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d8e974 { int m_finishing; };
struct hkThreadMemory_00d8e974 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d8e974* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d8e974 { hkBaseObject_00d8e974() {} virtual ~hkBaseObject_00d8e974() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d8e974 : hkBaseObject_00d8e974 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d8e974() : m_referenceCount(1) {} hkReferencedObject_00d8e974(const hkReferencedObject_00d8e974&) { m_referenceCount = 1; }
    hkReferencedObject_00d8e974(hkFinishLoadedObjectFlag_00d8e974) {}
    virtual ~hkReferencedObject_00d8e974() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d8e974* b = static_cast<hkReferencedObject_00d8e974*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d8e974* b = static_cast<hkReferencedObject_00d8e974*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d8e974> struct hkArray_00d8e974 { T_00d8e974* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d8e974() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d8e974(hkFinishLoadedObjectFlag_00d8e974) {}
  ~hkArray_00d8e974() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d8e974), 24); }
  T_00d8e974& operator[](int i) { return m_data[i]; } const T_00d8e974& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d8e974* begin() { return m_data; }
  void pushBack(const T_00d8e974& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d8e974)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00d8e974 : hkReferencedObject_00d8e974 { u32 m_8; int m_12;  Sh_00d8e974(hkFinishLoadedObjectFlag_00d8e974 f) : hkReferencedObject_00d8e974(f) { if (f.m_finishing) m_12 = 0; } virtual void a0(); }; struct Sr_00d8e974 : Sh_00d8e974 { Sr_00d8e974(hkFinishLoadedObjectFlag_00d8e974 f) : Sh_00d8e974(f) { m_12 = 26; } virtual void a1(); }; struct Cx_00d8e974 : Sr_00d8e974 { Cx_00d8e974(hkFinishLoadedObjectFlag_00d8e974 f) : Sr_00d8e974(f) { m_12 = 17; } virtual void a2(); }; struct CV_00d8e974 : Cx_00d8e974 { CV_00d8e974(hkFinishLoadedObjectFlag_00d8e974 f); virtual void a3(); };
CV_00d8e974::CV_00d8e974(hkFinishLoadedObjectFlag_00d8e974 f) : Cx_00d8e974(f) { if (f.m_finishing) m_12 = 6; }
// as ._ZN11CV_00d8e974C1E33hkFinishLoadedObjectFlag_00d8e974 00d8e974
