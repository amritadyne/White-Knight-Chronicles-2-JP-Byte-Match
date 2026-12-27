// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c8fe78 { char m_bool; hkBool_00c8fe78() {} hkBool_00c8fe78(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c8fe78 { int m_finishing; };
struct hkThreadMemory_00c8fe78 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c8fe78* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c8fe78 {  virtual ~hkBaseObject_00c8fe78() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c8fe78 : hkBaseObject_00c8fe78 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c8fe78() { m_referenceCount = 1; } hkReferencedObject_00c8fe78(const hkReferencedObject_00c8fe78&) { m_referenceCount = 1; }
    hkReferencedObject_00c8fe78(hkFinishLoadedObjectFlag_00c8fe78) {}
    virtual ~hkReferencedObject_00c8fe78() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c8fe78* b = static_cast<hkReferencedObject_00c8fe78*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c8fe78* b = static_cast<hkReferencedObject_00c8fe78*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c8fe78> struct hkArray_00c8fe78 { T_00c8fe78* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c8fe78() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c8fe78(hkFinishLoadedObjectFlag_00c8fe78) {}
  ~hkArray_00c8fe78() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c8fe78), 24); }
  T_00c8fe78& operator[](int i) { return m_data[i]; } const T_00c8fe78& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c8fe78* begin() { return m_data; }
  void pushBack(const T_00c8fe78& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c8fe78)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Cl { C0 }; struct Me_00c8fe78 { virtual void v0(); virtual void v1(); virtual void ar(void** p, int n, int sz, Cl cl); virtual void fr(void** p, int n, int sz, Cl cl); virtual void* al(int n, Cl cl); }; struct Fe_00c8fe78 { Fe_00c8fe78* m_n; }; struct Fl_00c8fe78 { Fe_00c8fe78* m_0; int m_4; Fe_00c8fe78* get() { Fe_00c8fe78* p = m_0; if (p) { m_4--; m_0 = p->m_n; return p; } return 0; } void put(void* q) { Fe_00c8fe78* p = (Fe_00c8fe78*)q; m_4++; p->m_n = m_0; m_0 = p; } }; struct Tm_00c8fe78 { u32 a; Me_00c8fe78* m_4; u32 z[7]; int m_36; Fl_00c8fe78 m_40[17]; int m_176[17]; s8 m_244[36]; int m_280[8]; int rw(int n) const { if (n <= 544) return m_244[(n + 15) >> 4]; return m_280[(n - 1) >> 10]; }  void* a1(int n, Cl cl); void* ab(int n, Cl cl); void* aa(int al, int n, Cl cl); }; struct Hd_00c8fe78 { u32 m_0; int m_4, m_8, m_12; }; void* Tm_00c8fe78::ab(int n, Cl cl) { const int t = n + 16; Fe_00c8fe78* p; if (t <= 8192) { const int r = rw(t); Fl_00c8fe78& l = m_40[r]; p = l.m_0; if (p) { l.m_4--; l.m_0 = p->m_n; } else { if (m_36 == 0) p = (Fe_00c8fe78*)m_4->al(m_176[r], cl); else { Fe_00c8fe78* a[4]; int k = m_36; if (k > 4) k = 4; m_4->ar((void**)a, k, m_176[r], cl); for (int i = 1; i < k; i++) l.put(a[i]); p = a[0]; } } } else p = (Fe_00c8fe78*)m_4->al(t, cl);  Hd_00c8fe78* h = (Hd_00c8fe78*)p; h->m_0 = 0x2345656; h->m_4 = n; h->m_8 = cl; return h + 1; }
// as ._ZN11Tm_00c8fe782abEi2Cl 00c8fe78
