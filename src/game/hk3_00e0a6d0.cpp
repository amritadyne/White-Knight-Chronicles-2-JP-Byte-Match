// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e0a6d0 { char m_bool; hkBool_00e0a6d0() {} hkBool_00e0a6d0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e0a6d0 { int m_finishing; };
struct hkThreadMemory_00e0a6d0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e0a6d0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e0a6d0 {  virtual ~hkBaseObject_00e0a6d0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e0a6d0 : hkBaseObject_00e0a6d0 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e0a6d0() { m_referenceCount = 1; } 
    hkReferencedObject_00e0a6d0(hkFinishLoadedObjectFlag_00e0a6d0) {}
    virtual ~hkReferencedObject_00e0a6d0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e0a6d0* b = static_cast<hkReferencedObject_00e0a6d0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e0a6d0* b = static_cast<hkReferencedObject_00e0a6d0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e0a6d0> struct hkArray_00e0a6d0 { T_00e0a6d0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e0a6d0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e0a6d0(hkFinishLoadedObjectFlag_00e0a6d0) {}
  ~hkArray_00e0a6d0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e0a6d0), 24); }
  T_00e0a6d0& operator[](int i) { return m_data[i]; } const T_00e0a6d0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e0a6d0* begin() { return m_data; }
  void pushBack(const T_00e0a6d0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e0a6d0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct En_00e0a6d0; struct Op_00e0a6d0 { u8 t; En_00e0a6d0* e; Op_00e0a6d0(En_00e0a6d0* x) : t(2), e(x) {} }; struct Pq_00e0a6d0 { void q(const Op_00e0a6d0&) __asm__("fn_00e3c820"); void q1() __asm__("fn_00e3e358"); void q2() __asm__("fn_00e3d648"); }; struct Ph_00e0a6d0 { u32 z[9]; int m_36; }; struct Wo_00e0a6d0; extern "C" { void fn_00e3c820(Pq_00e0a6d0&, const Op_00e0a6d0&); } struct En_00e0a6d0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); u16 m_4, m_6; u32 z[10]; Ph_00e0a6d0 m_48; }; extern "C" {  void fn_00e423d0(Wo_00e0a6d0*, En_00e0a6d0*); void fn_00e38ef0(Wo_00e0a6d0*, En_00e0a6d0*); void fn_00dfc2c8(En_00e0a6d0*); void fn_00e3f918(Wo_00e0a6d0*, En_00e0a6d0*); void fn_01056ba4(Ph_00e0a6d0*); void fn_00c922e8(En_00e0a6d0*); void fn_00e3e358(void*); void fn_00e3d648(void*); } struct Wo_00e0a6d0 { u32 z[33]; Pq_00e0a6d0* m_132; int m_136, m_140, m_144; int y; s8 m_152; s8 m_153; u8 x[6]; int m_160; hkBool_00e0a6d0 re(En_00e0a6d0* e); void pe() { m_136 = 0; fn_00e3e358(m_132); } void pf() { m_140 = 0; fn_00e3d648(m_132); } void ul() { m_153 = 1; if (--m_144 == 0 && !m_152) { if (m_136) { pe(); } if (m_160 == 1 && m_140) { pf(); } } } };
hkBool_00e0a6d0 Wo_00e0a6d0::re(En_00e0a6d0* e) { if (m_144 != 0) { { Op_00e0a6d0 o(e); m_132->q(o); } return false; } m_144++; fn_00e423d0(this, e); fn_00e38ef0(this, e); fn_00dfc2c8(e); m_153 = 0; fn_00e3f918(this, e); { Ph_00e0a6d0& p = e->m_48; if (p.m_36 != 0) fn_01056ba4(&p); } if (e->m_4 == 0) e->a6(); fn_00c922e8(e); ul(); return true; }
// as ._ZN11Wo_00e0a6d02reEP11En_00e0a6d0 00e0a6d0
