// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00da4c50 { char m_bool; hkBool_00da4c50() {} hkBool_00da4c50(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00da4c50 { int m_finishing; };
struct hkThreadMemory_00da4c50 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00da4c50* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00da4c50 {  virtual ~hkBaseObject_00da4c50() {} virtual void __first_virtual(); };
struct hkReferencedObject_00da4c50 : hkBaseObject_00da4c50 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00da4c50() { m_referenceCount = 1; } 
    hkReferencedObject_00da4c50(hkFinishLoadedObjectFlag_00da4c50) {}
    virtual ~hkReferencedObject_00da4c50() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da4c50* b = static_cast<hkReferencedObject_00da4c50*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00da4c50* b = static_cast<hkReferencedObject_00da4c50*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00da4c50> struct hkArray_00da4c50 { T_00da4c50* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00da4c50() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00da4c50(hkFinishLoadedObjectFlag_00da4c50) {}
  ~hkArray_00da4c50() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00da4c50), 24); }
  T_00da4c50& operator[](int i) { return m_data[i]; } const T_00da4c50& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00da4c50* begin() { return m_data; }
  void pushBack(const T_00da4c50& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00da4c50)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00da4c50; struct Ty_00da4c50 { u32 z[3]; int m_12; }; struct Cb_00da4c50 { const Ty_00da4c50* m_0; }; struct Dp_00da4c50; struct In_00da4c50 { const Dp_00da4c50* m_0; u32 z[19]; u32 m_80; }; struct Mg_00da4c50; typedef Sh_00da4c50* (*Fn)(const Cb_00da4c50& a, const Cb_00da4c50& b, const In_00da4c50& i, Mg_00da4c50* m); struct Dp_00da4c50 { u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fn m_2464[1][5]; };
Sh_00da4c50* f_00da4c50(const Cb_00da4c50& a, const Cb_00da4c50& b, const In_00da4c50& i, void* m) { const Dp_00da4c50* d = i.m_0; const int x = a.m_0->m_12, y = b.m_0->m_12; int k; if (i.m_80) k = d->m_1440[x][y]; else k = d->m_416[x][y]; return d->m_2464[k][0](a, b, i, (Mg_00da4c50*)m); }
// as ._Z10f_00da4c50RK11Cb_00da4c50S1_RK11In_00da4c50Pv 00da4c50
