// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c90108 { char m_bool; hkBool_00c90108() {} hkBool_00c90108(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c90108 { int m_finishing; };
struct hkThreadMemory_00c90108 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c90108* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c90108 {  virtual ~hkBaseObject_00c90108() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c90108 : hkBaseObject_00c90108 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00c90108() : m_referenceCount(1) {} 
    hkReferencedObject_00c90108(hkFinishLoadedObjectFlag_00c90108) {}
    virtual ~hkReferencedObject_00c90108() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c90108* b = static_cast<hkReferencedObject_00c90108*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c90108* b = static_cast<hkReferencedObject_00c90108*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c90108> struct hkArray_00c90108 { T_00c90108* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c90108() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c90108(hkFinishLoadedObjectFlag_00c90108) {}
  ~hkArray_00c90108() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c90108), 24); }
  T_00c90108& operator[](int i) { return m_data[i]; } const T_00c90108& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c90108* begin() { return m_data; }
  void pushBack(const T_00c90108& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c90108)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Cl { C0 = 0, C24 = 24, CM = 255 }; struct Me_00c90108 { virtual void v0(); virtual void v1(); virtual void ar(void** p, int n, int sz, Cl cl); virtual void fr(void** p, int n, int sz, Cl cl); virtual void* al(int n, Cl cl); virtual void de(void* p, int n, Cl cl); }; struct Fe_00c90108 { Fe_00c90108* m_n; }; struct Fl_00c90108 { Fe_00c90108* m_0; int m_4; Fe_00c90108* get() { Fe_00c90108* p = m_0; if (p) { m_4--; m_0 = p->m_n; } return p; } void put(void* q) { Fe_00c90108* p = (Fe_00c90108*)q; m_4++; p->m_n = m_0; m_0 = p; } }; struct Sk_00c90108 { u32 a, b, c, d; }; struct Sj_00c90108 { int m_0; char* m_4; char* m_8; char* m_12; }; struct Tm_00c90108 { u32 a; Me_00c90108* m_4; u32 z[2]; Sj_00c90108 m_16; u32 y; int m_36; Fl_00c90108 m_40[17]; int m_176[17]; s8 m_244[36]; int m_280[8]; int rw(int n) const { if (n <= 544) return m_244[(n + 15) >> 4]; return m_280[(n - 1) >> 10]; } inline void fu(int r, void* p, Cl cl) { const int sz = m_176[r]; const int t = m_36; if (t == 0) { m_4->de(p, sz, cl); return; } Fl_00c90108& l = m_40[r]; int k = l.m_4; const int h = t / 2; while (k > h) { int c = k - h; if (c > 4) c = 4; Fe_00c90108* a[4]; for (int i = 0; i < c; i++) a[i] = l.get(); k -= c; m_4->fr((void**)a, c, sz, cl); } l.put(p); } inline void dx(void* p, int n, Cl cl) { if (p) { if (n > 8192) { m_4->de(p, n, cl); return; } const int r = rw(n); if (m_40[r].m_4 >= m_36) { fu(r, p, cl); return; } m_40[r].put(p); } } void dc(void* p, int n, Cl cl); void f1(void* p); void f2(); void f3(void* p); }; struct Hd_00c90108 { u32 m_0; int m_4; Cl m_8; int m_12; }; void Tm_00c90108::f2() { char* p = m_16.m_8 - 16; const int n = m_16.m_12 - m_16.m_8 + 16; m_16 = *(Sj_00c90108*)p; dx(p, n, C24); }
// as ._ZN11Tm_00c901082f2Ev 00c90108
