// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e07a30 { char m_bool; hkBool_00e07a30() {} hkBool_00e07a30(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e07a30 { int m_finishing; };
struct hkThreadMemory_00e07a30 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e07a30* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e07a30 {  virtual ~hkBaseObject_00e07a30() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e07a30 : hkBaseObject_00e07a30 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e07a30() { m_referenceCount = 1; } 
    hkReferencedObject_00e07a30(hkFinishLoadedObjectFlag_00e07a30) {}
    virtual ~hkReferencedObject_00e07a30() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e07a30* b = static_cast<hkReferencedObject_00e07a30*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e07a30* b = static_cast<hkReferencedObject_00e07a30*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e07a30> struct hkArray_00e07a30 { T_00e07a30* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e07a30() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e07a30(hkFinishLoadedObjectFlag_00e07a30) {}
  ~hkArray_00e07a30() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e07a30), 24); }
  T_00e07a30& operator[](int i) { return m_data[i]; } const T_00e07a30& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e07a30* begin() { return m_data; }
  void pushBack(const T_00e07a30& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e07a30)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cb_00e07a30 { u32 z; }; struct Sh_00e07a30; struct Ca_00e07a30 { u32 z[5]; Cb_00e07a30 m_20; }; struct Ph_00e07a30 { u32 z[4]; Ca_00e07a30 m_16; }; struct Op_00e07a30 { u8 m_0; Ph_00e07a30* a; Ph_00e07a30* b; u32 z[1]; Op_00e07a30(Ph_00e07a30* x, Ph_00e07a30* y) : m_0(19), a(x), b(y) {} }; struct Pr_00e07a30 { Cb_00e07a30* a; Cb_00e07a30* b; }; struct Bp_00e07a30 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual void s14(); virtual void s15(); virtual void s16(); virtual void s17(); virtual void s18(); virtual void s19(); virtual bool ov(const Cb_00e07a30* a, const Cb_00e07a30* b) const; }; struct F1_00e07a30 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual hkBool_00e07a30 en(const Ca_00e07a30& a, const Ca_00e07a30& b) const; u32 z; }; struct F2_00e07a30 { virtual ~F2_00e07a30(); }; struct Ft_00e07a30 : F1_00e07a30 { F2_00e07a30 m_8; }; struct Dl_00e07a30 { void ad(Pr_00e07a30* p, int n, const void* f) __asm__("fn_01056c54"); }; struct Qu_00e07a30; extern "C" { void fn_00e3c820(Qu_00e07a30* q, const Op_00e07a30& o); int fn_00e80fb4(const Ca_00e07a30& a, const Ca_00e07a30& b); } struct Wc_00e07a30 { u32 z[21]; Bp_00e07a30* m_84; u32 y[2]; Dl_00e07a30* m_96; u32 x[5]; Ft_00e07a30* m_120; u32 w[2]; Qu_00e07a30* m_132; u32 v[2]; int m_144; void ap(Ph_00e07a30* a, Ph_00e07a30* b); }; void Wc_00e07a30::ap(Ph_00e07a30* a, Ph_00e07a30* b) {  if (m_144) { Op_00e07a30 o(a, b); fn_00e3c820(m_132, o); return; } Pr_00e07a30 p; if (m_84->ov(&a->m_16.m_20, &b->m_16.m_20)) { if (m_120->en(a->m_16, b->m_16)) { if (!fn_00e80fb4(a->m_16, b->m_16)) {  p.a = &a->m_16.m_20; p.b = &b->m_16.m_20; m_96->ad(&p, 1, m_120 ? &m_120->m_8 : 0); } } } }
// as ._ZN11Wc_00e07a302apEP11Ph_00e07a30S1_ 00e07a30
