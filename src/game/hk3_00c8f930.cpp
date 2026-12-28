// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c8f930_00c8f930 { char m_bool; hkBool_00c8f930_00c8f930() {} hkBool_00c8f930_00c8f930(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c8f930_00c8f930 { int m_finishing; };
struct hkThreadMemory_00c8f930_00c8f930 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c8f930_00c8f930* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c8f930_00c8f930 { hkBaseObject_00c8f930_00c8f930() { }  hkBaseObject_00c8f930_00c8f930(int) {} virtual ~hkBaseObject_00c8f930_00c8f930() ; virtual void __first_virtual(); };
struct hkReferencedObject_00c8f930_00c8f930 : hkBaseObject_00c8f930_00c8f930 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00c8f930_00c8f930() : m_referenceCount(1) {} hkReferencedObject_00c8f930_00c8f930(const hkReferencedObject_00c8f930_00c8f930&) { m_referenceCount = 1; }
    hkReferencedObject_00c8f930_00c8f930(hkFinishLoadedObjectFlag_00c8f930_00c8f930) {}
    virtual ~hkReferencedObject_00c8f930_00c8f930() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c8f930_00c8f930* b = static_cast<hkReferencedObject_00c8f930_00c8f930*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c8f930_00c8f930* b = static_cast<hkReferencedObject_00c8f930_00c8f930*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c8f930_00c8f930> struct hkArray_00c8f930_00c8f930 { T_00c8f930_00c8f930* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c8f930_00c8f930() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c8f930_00c8f930(hkFinishLoadedObjectFlag_00c8f930_00c8f930) {}
  ~hkArray_00c8f930_00c8f930() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c8f930_00c8f930), 24); }
  T_00c8f930_00c8f930& operator[](int i) { return m_data[i]; } const T_00c8f930_00c8f930& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c8f930_00c8f930* begin() { return m_data; }
  void pushBack(const T_00c8f930_00c8f930& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c8f930_00c8f930)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Cl { C0 = 0, C24 = 24, CM = 255 }; struct Me_00c8f930_00c8f930 { virtual void v0(); virtual void v1(); virtual void ar(void** p, int n, int sz, Cl cl); virtual void fr(void** p, int n, int sz, Cl cl); virtual void* al(int n, Cl cl); virtual void de(void* p, int n, Cl); }; struct Fe_00c8f930_00c8f930 { Fe_00c8f930_00c8f930* m_n; }; struct Fl_00c8f930_00c8f930 { Fe_00c8f930_00c8f930* m_0; int m_4; Fe_00c8f930_00c8f930* get() { Fe_00c8f930_00c8f930* p = m_0; if (p) { m_4--; m_0 = p->m_n; } return p; } void gn(void** a, int c) { for (int i = 0; i < c; i++) a[i] = get(); } void put(void* q) { Fe_00c8f930_00c8f930* p = (Fe_00c8f930_00c8f930*)q; m_4++; p->m_n = m_0; m_0 = p; } }; struct Sk_00c8f930_00c8f930 { u32 a, b, c, d; }; struct Sj_00c8f930_00c8f930 { int m_0; char* m_4; char* m_8; char* m_12; }; struct Tm_00c8f930_00c8f930 { u32 a; Me_00c8f930_00c8f930* m_4; u32 z[2]; Sj_00c8f930_00c8f930 m_16; u32 y; int m_36; Fl_00c8f930_00c8f930 m_40[17]; int m_176[17]; s8 m_244[36]; int m_280[8]; int rw(int n) const { if (n <= 544) return m_244[(n + 15) >> 4]; return m_280[(n - 1) >> 10]; } inline void fu(int r, void* p, Cl cl) { const int sz = m_176[r]; const int t = m_36; if (t == 0) { m_4->de(p, sz, cl); return; } Fl_00c8f930_00c8f930& l = m_40[r]; int k = l.m_4; const int h = t / 2; while (k > h) { int c = k - h; if (c > 4) c = 4; void* a[4]; for (int i = 0; i < c; i++) a[i] = l.get(); k -= c; m_4->fr(a, c, sz, cl); } l.put(p); } inline void dx(void* p, int n, Cl cl) { if (p) { if (n <= 8192) { const int r = rw(n); if (m_40[r].m_4 >= m_36) fu(r, p, cl); else m_40[r].put(p); } else { m_4->de(p, n, cl); } } } void dc(void* p, int n, Cl cl); void f1(void* p); void f2(); void f3(void* p); }; struct Hd_00c8f930_00c8f930 { u32 m_0; int m_4; Cl m_8; int m_12; }; void Tm_00c8f930_00c8f930::dc(void* p, int n, Cl cl) { dx(p, n, cl); }
// as ._ZN20Tm_00c8f930_00c8f9302dcEPvi2Cl 00c8f930
