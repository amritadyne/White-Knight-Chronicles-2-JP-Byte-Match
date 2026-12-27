// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dae5a0 { char m_bool; hkBool_00dae5a0() {} hkBool_00dae5a0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dae5a0 { int m_finishing; };
struct hkThreadMemory_00dae5a0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dae5a0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dae5a0 {  virtual ~hkBaseObject_00dae5a0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dae5a0 : hkBaseObject_00dae5a0 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dae5a0() { m_referenceCount = 1; } hkReferencedObject_00dae5a0(const hkReferencedObject_00dae5a0&) { m_referenceCount = 1; }
    hkReferencedObject_00dae5a0(hkFinishLoadedObjectFlag_00dae5a0) {}
    virtual ~hkReferencedObject_00dae5a0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dae5a0* b = static_cast<hkReferencedObject_00dae5a0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dae5a0* b = static_cast<hkReferencedObject_00dae5a0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dae5a0> struct hkArray_00dae5a0 { T_00dae5a0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dae5a0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dae5a0(hkFinishLoadedObjectFlag_00dae5a0) {}
  ~hkArray_00dae5a0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dae5a0), 24); }
  T_00dae5a0& operator[](int i) { return m_data[i]; } const T_00dae5a0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dae5a0* begin() { return m_data; }
  void pushBack(const T_00dae5a0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dae5a0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mg_00dae5a0; struct Sh_00dae5a0 { u32 z[5]; u8* m_20; }; struct Sb_00dae5a0 { u32 z[9]; int m_36; }; struct Cd_00dae5a0 { const Sh_00dae5a0* m_0; }; struct BA_00dae5a0 : hkReferencedObject_00dae5a0 { u32 z[14]; BA_00dae5a0(Mg_00dae5a0* m) __asm__("._ZN14hkpBvTreeAgentC1EP13hkpContactMgr");  static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dae5a0* b = static_cast<hkReferencedObject_00dae5a0*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual ~BA_00dae5a0(); virtual void a0(); }; struct MA_00dae5a0 : BA_00dae5a0 { MA_00dae5a0(Mg_00dae5a0* m) : BA_00dae5a0(m) {} virtual void a0(); }; struct MB_L0_00dae5a0 : BA_00dae5a0 { template <class A0_00dae5a0> MB_L0_00dae5a0(A0_00dae5a0 a0) : BA_00dae5a0(a0) {} template <class A0_00dae5a0, class A1_00dae5a0> MB_L0_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1) : BA_00dae5a0(a0, a1) {} template <class A0_00dae5a0, class A1_00dae5a0, class A2_00dae5a0> MB_L0_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1, A2_00dae5a0 a2) : BA_00dae5a0(a0, a1, a2) {} template <class A0_00dae5a0, class A1_00dae5a0, class A2_00dae5a0, class A3_00dae5a0> MB_L0_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1, A2_00dae5a0 a2, A3_00dae5a0 a3) : BA_00dae5a0(a0, a1, a2, a3) {} template <class A0_00dae5a0, class A1_00dae5a0, class A2_00dae5a0, class A3_00dae5a0, class A4_00dae5a0> MB_L0_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1, A2_00dae5a0 a2, A3_00dae5a0 a3, A4_00dae5a0 a4) : BA_00dae5a0(a0, a1, a2, a3, a4) {} template <class A0_00dae5a0, class A1_00dae5a0, class A2_00dae5a0, class A3_00dae5a0, class A4_00dae5a0, class A5_00dae5a0> MB_L0_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1, A2_00dae5a0 a2, A3_00dae5a0 a3, A4_00dae5a0 a4, A5_00dae5a0 a5) : BA_00dae5a0(a0, a1, a2, a3, a4, a5) {} }; struct MB_L1_00dae5a0 : MB_L0_00dae5a0 { template <class A0_00dae5a0> MB_L1_00dae5a0(A0_00dae5a0 a0) : MB_L0_00dae5a0(a0) {} template <class A0_00dae5a0, class A1_00dae5a0> MB_L1_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1) : MB_L0_00dae5a0(a0, a1) {} template <class A0_00dae5a0, class A1_00dae5a0, class A2_00dae5a0> MB_L1_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1, A2_00dae5a0 a2) : MB_L0_00dae5a0(a0, a1, a2) {} template <class A0_00dae5a0, class A1_00dae5a0, class A2_00dae5a0, class A3_00dae5a0> MB_L1_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1, A2_00dae5a0 a2, A3_00dae5a0 a3) : MB_L0_00dae5a0(a0, a1, a2, a3) {} template <class A0_00dae5a0, class A1_00dae5a0, class A2_00dae5a0, class A3_00dae5a0, class A4_00dae5a0> MB_L1_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1, A2_00dae5a0 a2, A3_00dae5a0 a3, A4_00dae5a0 a4) : MB_L0_00dae5a0(a0, a1, a2, a3, a4) {} template <class A0_00dae5a0, class A1_00dae5a0, class A2_00dae5a0, class A3_00dae5a0, class A4_00dae5a0, class A5_00dae5a0> MB_L1_00dae5a0(A0_00dae5a0 a0, A1_00dae5a0 a1, A2_00dae5a0 a2, A3_00dae5a0 a3, A4_00dae5a0 a4, A5_00dae5a0 a5) : MB_L0_00dae5a0(a0, a1, a2, a3, a4, a5) {} }; struct MB_00dae5a0 : MB_L1_00dae5a0 { MB_00dae5a0(Mg_00dae5a0* m) : MB_L1_00dae5a0(m) {} virtual void a0(); }; static inline int k(const Cd_00dae5a0& c) { return ((const Sb_00dae5a0*)c.m_0->m_20)->m_36; }
void* f_00dae5a0(const Cd_00dae5a0& a, const Cd_00dae5a0& b, const void*, Mg_00dae5a0* m) { const Sb_00dae5a0* y = (const Sb_00dae5a0*)b.m_0->m_20; const Sb_00dae5a0* x = (const Sb_00dae5a0*)a.m_0->m_20; if (x->m_36 < y->m_36) return new MA_00dae5a0(m); return new MB_00dae5a0(m); }
// as ._Z10f_00dae5a0RK11Cd_00dae5a0S1_PKvP11Mg_00dae5a0 00dae5a0
