// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d17860 { char m_bool; hkBool_00d17860() {} hkBool_00d17860(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d17860 { int m_finishing; };
struct hkThreadMemory_00d17860 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d17860* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d17860 {  virtual ~hkBaseObject_00d17860() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d17860 : hkBaseObject_00d17860 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d17860() { m_referenceCount = 1; } 
    hkReferencedObject_00d17860(hkFinishLoadedObjectFlag_00d17860) {}
    virtual ~hkReferencedObject_00d17860() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d17860* b = static_cast<hkReferencedObject_00d17860*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d17860* b = static_cast<hkReferencedObject_00d17860*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d17860> struct hkArray_00d17860 { T_00d17860* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d17860() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d17860(hkFinishLoadedObjectFlag_00d17860) {}
  ~hkArray_00d17860() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d17860), 24); }
  T_00d17860& operator[](int i) { return m_data[i]; } const T_00d17860& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d17860* begin() { return m_data; }
  void pushBack(const T_00d17860& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d17860)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Fe_00d17860 { Fe_00d17860* m_n; }; struct Fl_00d17860 { Fe_00d17860* m_0; int m_4; Fe_00d17860* get() { Fe_00d17860* p = m_0; if (p) { m_4--; m_0 = p->m_n; } return p; } }; struct Tm_00d17860 { u32 a; u32 z[3]; char* m_16; u32 y[2]; char* m_28; u32 x[2]; Fl_00d17860 m_40[17]; void* sl(int r, int c) __asm__("fn_00c8e418"); void* al(int r, int c) { Fl_00d17860& l = m_40[r]; void* p = l.get(); if (!p) p = sl(r, c); return p; } void f1(void* p) __asm__("fn_00c90708"); }; struct Mp_00d17860 { u32 z[2]; int m_8; u32 gi(u32 k) const __asm__("fn_00cb8954"); u32 gd(u32 k, u32 d) const __asm__("fn_00cb88d8"); int rm(u32 k, u32 v) __asm__("fn_00cb92e4"); hkBool_00d17860 has(u32 k) const { return (int)gi(k) <= m_8; } }; struct Nv_00d17860 { u32 a; void* b; }; struct Kl_00d17860 { void* m_0; Nv_00d17860* m_4; int m_8; }; struct Rc_00d17860 { void* m_0; u32 m_4; Kl_00d17860* m_8; u32 z[3]; }; static inline void fr(void* p) { ((Tm_00d17860*)TM)->f1(p); } struct Nr_00d17860 { void g(Rc_00d17860* a, int n, Mp_00d17860& m); }; void Nr_00d17860::g(Rc_00d17860* a, int n, Mp_00d17860& m) { for (int i = 0; i < n; i++) { Rc_00d17860& r = a[i]; Kl_00d17860* k = r.m_8; if (k && m.has((u32)k) && m.gd((u32)k, 0)) { Nv_00d17860* e = k->m_4; for (int j = 0; j < k->m_8; j++) fr(e[j].b); fr(e); fr(k->m_0); fr(k); m.rm((u32)k, 0); } fr(r.m_0); } fr(a); }
// as ._ZN11Nr_00d178601gEP11Rc_00d17860iR11Mp_00d17860 00d17860
