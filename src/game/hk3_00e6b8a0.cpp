// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e6b8a0 { char m_bool; hkBool_00e6b8a0() {} hkBool_00e6b8a0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e6b8a0 { int m_finishing; };
struct hkThreadMemory_00e6b8a0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e6b8a0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e6b8a0 {  virtual ~hkBaseObject_00e6b8a0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e6b8a0 : hkBaseObject_00e6b8a0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e6b8a0() { m_referenceCount = 1; } 
    hkReferencedObject_00e6b8a0(hkFinishLoadedObjectFlag_00e6b8a0) {}
    virtual ~hkReferencedObject_00e6b8a0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e6b8a0* b = static_cast<hkReferencedObject_00e6b8a0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e6b8a0* b = static_cast<hkReferencedObject_00e6b8a0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e6b8a0> struct hkArray_00e6b8a0 { T_00e6b8a0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e6b8a0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e6b8a0(hkFinishLoadedObjectFlag_00e6b8a0) {}
  ~hkArray_00e6b8a0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e6b8a0), 24); }
  T_00e6b8a0& operator[](int i) { return m_data[i]; } const T_00e6b8a0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e6b8a0* begin() { return m_data; }
  void pushBack(const T_00e6b8a0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e6b8a0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00e6b8a0 { u32 z[3]; u32 m_12; }; struct Co_00e6b8a0 { Sh_00e6b8a0* m_0; }; struct Cp_00e6b8a0; struct Ev_00e6b8a0 { Cp_00e6b8a0* a; Co_00e6b8a0* b; int m_8; Ev_00e6b8a0(Cp_00e6b8a0* p, Co_00e6b8a0* c) : a(p), b(c), m_8(0) {} }; struct Li_00e6b8a0 { virtual void ad(Ev_00e6b8a0& e); }; struct Ag_00e6b8a0; struct In_00e6b8a0; typedef Ag_00e6b8a0* (*Cf)(const Co_00e6b8a0& a, const Co_00e6b8a0& b, const In_00e6b8a0& i, void* m); struct Fe_00e6b8a0 { Cf f0; void* f1; void* f2; void* f3; void* f4; }; struct Ds_00e6b8a0 { u8 z[416]; u8 m_416[64][32]; Fe_00e6b8a0 m_2464[228]; u32 m_7024; const Fe_00e6b8a0& ge(u32 a, u32 b) const { return m_2464[m_416[a][b]]; } }; struct In_00e6b8a0 { Ds_00e6b8a0* m_0; u32 z[19]; u32 m_80; u32 y[31]; u32* m_208; u32 x[10]; }; struct Wd_00e6b8a0 { u32 z[29]; In_00e6b8a0* m_116; }; struct Dt_00e6b8a0 { Ag_00e6b8a0* a; Co_00e6b8a0* b; }; struct Ax_00e6b8a0 { Dt_00e6b8a0* m_data; int m_size; int m_c; Dt_00e6b8a0& ex() { if (m_size == (m_c & 0x3fffffff)) gr(8); return m_data[m_size++]; } void gr(int n) __asm__("._ZN11A0_00c866201rEi"); }; struct Cp_00e6b8a0 : hkReferencedObject_00e6b8a0 { Wd_00e6b8a0* m_8; u32 z; Co_00e6b8a0 m_16; u32 y[29]; hkArray_00e6b8a0<Li_00e6b8a0*> m_136; u32 x[47]; Ax_00e6b8a0 m_336; hkBool_00e6b8a0 m_348; void ad(Co_00e6b8a0* c); }; static inline Ag_00e6b8a0* na(const Co_00e6b8a0& a, const Co_00e6b8a0& b, const In_00e6b8a0& i, void* m) { Cf f = i.m_0->ge(a.m_0->m_12, b.m_0->m_12).f0; return f(a, b, i, m); } void Cp_00e6b8a0::ad(Co_00e6b8a0* c) { if (!c->m_0) return; { Ev_00e6b8a0 e(this, c); hkArray_00e6b8a0<Li_00e6b8a0*>& a = m_136; for (int i = a.m_size - 1; i >= 0; i--) { Li_00e6b8a0* l = a[i]; if (l) l->ad(e); } if (e.m_8) return; } Dt_00e6b8a0& d = m_336.ex(); { In_00e6b8a0 in = *m_8->m_116; in.m_80 = 0; in.m_208 = &in.m_0->m_7024; d.a = na(m_16, *c, in, 0); d.b = c; } m_348 = true; }
// as ._ZN11Cp_00e6b8a02adEP11Co_00e6b8a0 00e6b8a0
