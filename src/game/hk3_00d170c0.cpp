// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d170c0 { char m_bool; hkBool_00d170c0() {} hkBool_00d170c0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d170c0 { int m_finishing; };
struct hkThreadMemory_00d170c0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d170c0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d170c0 {  virtual ~hkBaseObject_00d170c0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d170c0 : hkBaseObject_00d170c0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d170c0() { m_referenceCount = 1; } 
    hkReferencedObject_00d170c0(hkFinishLoadedObjectFlag_00d170c0) {}
    virtual ~hkReferencedObject_00d170c0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d170c0* b = static_cast<hkReferencedObject_00d170c0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d170c0* b = static_cast<hkReferencedObject_00d170c0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d170c0> struct hkArray_00d170c0 { T_00d170c0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d170c0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d170c0(hkFinishLoadedObjectFlag_00d170c0) {}
  ~hkArray_00d170c0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d170c0), 24); }
  T_00d170c0& operator[](int i) { return m_data[i]; } const T_00d170c0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d170c0* begin() { return m_data; }
  void pushBack(const T_00d170c0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d170c0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct TM3_00d170c0 { void fs(void* p) __asm__("fn_00c90708"); }; struct It_00d170c0 { u32 a; char* m_4; }; struct Rw_00d170c0 { char* m_0; It_00d170c0* m_4; int m_8; u32 y[2]; }; struct RG_00d170c0 { void fs(Rw_00d170c0* r, int n); };
#define T3 ((TM3_00d170c0*)TM)
void RG_00d170c0::fs(Rw_00d170c0* r, int n) { for (int j = 0; j < n; j++) { Rw_00d170c0& w = r[j]; It_00d170c0* t = w.m_4; for (int i = 0; i < w.m_8; i++) T3->fs(t[i].m_4); T3->fs(t); T3->fs(w.m_0); } T3->fs(r); }
// as ._ZN11RG_00d170c02fsEP11Rw_00d170c0i 00d170c0
