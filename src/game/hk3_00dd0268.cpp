// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd0268 { char m_bool; hkBool_00dd0268() {} hkBool_00dd0268(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd0268 { int m_finishing; };
struct hkThreadMemory_00dd0268 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd0268* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd0268 {  virtual ~hkBaseObject_00dd0268() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd0268 : hkBaseObject_00dd0268 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd0268() { m_referenceCount = 1; } 
    hkReferencedObject_00dd0268(hkFinishLoadedObjectFlag_00dd0268) {}
    virtual ~hkReferencedObject_00dd0268() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd0268* b = static_cast<hkReferencedObject_00dd0268*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd0268* b = static_cast<hkReferencedObject_00dd0268*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd0268> struct hkArray_00dd0268 { T_00dd0268* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd0268() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd0268(hkFinishLoadedObjectFlag_00dd0268) {}
  ~hkArray_00dd0268() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd0268), 24); }
  T_00dd0268& operator[](int i) { return m_data[i]; } const T_00dd0268& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd0268* begin() { return m_data; }
  void pushBack(const T_00dd0268& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd0268)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cb_00dd0268; struct In_00dd0268; struct Mg_00dd0268; struct Sh_00dd0268 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void ov(const Cb_00dd0268* a, const Cb_00dd0268* b, const In_00dd0268& i); u32 z[2]; int m_12; }; struct Cb_00dd0268 { Sh_00dd0268* m_0; u32 z[2]; const Cb_00dd0268* m_12; }; static inline const Cb_00dd0268* rt(const Cb_00dd0268* c) { while (c->m_12) c = c->m_12; return c; } struct Ag_00dd0268 { virtual void v0(); virtual void v1(); u16 m_4, m_6; Mg_00dd0268* m_8; Ag_00dd0268(Mg_00dd0268* m) : m_6(1), m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { Ag_00dd0268* b = (Ag_00dd0268*)TM->allocateChunk(n, 32); b->m_4 = (u16)n; return b; } }; struct Pa_L0_00dd0268 : Ag_00dd0268 { template <class A0_00dd0268> Pa_L0_00dd0268(A0_00dd0268 a0) : Ag_00dd0268(a0) {} template <class A0_00dd0268, class A1_00dd0268> Pa_L0_00dd0268(A0_00dd0268 a0, A1_00dd0268 a1) : Ag_00dd0268(a0, a1) {} template <class A0_00dd0268, class A1_00dd0268, class A2_00dd0268> Pa_L0_00dd0268(A0_00dd0268 a0, A1_00dd0268 a1, A2_00dd0268 a2) : Ag_00dd0268(a0, a1, a2) {} template <class A0_00dd0268, class A1_00dd0268, class A2_00dd0268, class A3_00dd0268> Pa_L0_00dd0268(A0_00dd0268 a0, A1_00dd0268 a1, A2_00dd0268 a2, A3_00dd0268 a3) : Ag_00dd0268(a0, a1, a2, a3) {} template <class A0_00dd0268, class A1_00dd0268, class A2_00dd0268, class A3_00dd0268, class A4_00dd0268> Pa_L0_00dd0268(A0_00dd0268 a0, A1_00dd0268 a1, A2_00dd0268 a2, A3_00dd0268 a3, A4_00dd0268 a4) : Ag_00dd0268(a0, a1, a2, a3, a4) {} template <class A0_00dd0268, class A1_00dd0268, class A2_00dd0268, class A3_00dd0268, class A4_00dd0268, class A5_00dd0268> Pa_L0_00dd0268(A0_00dd0268 a0, A1_00dd0268 a1, A2_00dd0268 a2, A3_00dd0268 a3, A4_00dd0268 a4, A5_00dd0268 a5) : Ag_00dd0268(a0, a1, a2, a3, a4, a5) {} }; struct Pa_00dd0268 : Pa_L0_00dd0268 { const Cb_00dd0268* m_12; const Cb_00dd0268* m_16; Sh_00dd0268* m_20; Sh_00dd0268* m_24; int m_28, m_32; Pa_00dd0268(const Cb_00dd0268* a, const Cb_00dd0268* b, const In_00dd0268& i, Mg_00dd0268* m) : Pa_L0_00dd0268(m) { m_12 = rt(a); m_16 = rt(b); m_28 = a->m_0->m_12; m_32 = b->m_0->m_12; if (m_28 == 29) { Sh_00dd0268* s = a->m_0; s->ov(rt(a), rt(b), i); m_20 = s; } if (m_32 == 29) { Sh_00dd0268* s = b->m_0; s->ov(rt(b), rt(a), i); m_24 = s; } } virtual void v0(); };
Ag_00dd0268* f_00dd0268(const Cb_00dd0268* a, const Cb_00dd0268* b, const In_00dd0268* i, Mg_00dd0268* m) { return new Pa_00dd0268(a, b, *i, m); }
// as ._Z10f_00dd0268PK11Cb_00dd0268S1_PK11In_00dd0268P11Mg_00dd0268 00dd0268
