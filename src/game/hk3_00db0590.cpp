// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db0590 { char m_bool; hkBool_00db0590() {} hkBool_00db0590(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db0590 { int m_finishing; };
struct hkThreadMemory_00db0590 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db0590* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db0590 {  virtual ~hkBaseObject_00db0590() {} virtual void __first_virtual(); };
struct hkReferencedObject_00db0590 : hkBaseObject_00db0590 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00db0590() { m_referenceCount = 1; } 
    hkReferencedObject_00db0590(hkFinishLoadedObjectFlag_00db0590) {}
    virtual ~hkReferencedObject_00db0590() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db0590* b = static_cast<hkReferencedObject_00db0590*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db0590* b = static_cast<hkReferencedObject_00db0590*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db0590> struct hkArray_00db0590 { T_00db0590* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db0590() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db0590(hkFinishLoadedObjectFlag_00db0590) {}
  ~hkArray_00db0590() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db0590), 24); }
  T_00db0590& operator[](int i) { return m_data[i]; } const T_00db0590& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db0590* begin() { return m_data; }
  void pushBack(const T_00db0590& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db0590)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cd_00db0590 { const void* m_0; u32 m_4; const void* m_8; u32 m_12; }; struct Mg_00db0590; struct In_00db0590; enum Ty { T0, T1, T2, T3 }; struct Fa_00db0590 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual Ty ge(const Cd_00db0590& a, const Cd_00db0590& b, const In_00db0590& i); }; struct In_00db0590 { u32 m_0; u32 z[15]; Fa_00db0590* m_64; }; struct Ag_00db0590 : hkReferencedObject_00db0590 { Mg_00db0590* m_8; Ag_00db0590(Mg_00db0590* m) : m_8(m) {} void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db0590* p = (hkReferencedObject_00db0590*)TM->allocateChunk(n, 32); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {}  }; struct SA_00db0590 : hkReferencedObject_00db0590 { u32 z[12]; SA_00db0590(const Cd_00db0590& a, const Cd_00db0590& b, const In_00db0590& i, Mg_00db0590* m) __asm__("fn_00db4e78"); void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db0590* p = (hkReferencedObject_00db0590*)TM->allocateChunk(n, 32); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {}  }; struct SB_00db0590 : SA_00db0590 { virtual void q0(); SB_00db0590(const Cd_00db0590& a, const Cd_00db0590& b, const In_00db0590& i, Mg_00db0590* m) : SA_00db0590(a, b, i, m) {} }; static inline V4 zz() { return (V4)vec_splat_u32(0); } struct A3_00db0590 { void* d; int n; int c; A3_00db0590() : d(0), n(0), c(0x80000000) {} void in() __asm__("fn_00e7c0b8"); }; struct BS_00db0590 : Ag_00db0590 { u32 m_12; V4 m_16, m_32; A3_00db0590 m_48; virtual void b0(); BS_00db0590(const In_00db0590& i, Mg_00db0590* m) : Ag_00db0590(m) { m_12 = i.m_0; const V4 z = {0,0,0,0}; m_16 = z; m_32 = z; m_48.in(); } }; struct BX_00db0590 : BS_00db0590 { virtual void b0(); BX_00db0590(const In_00db0590& i, Mg_00db0590* m) : BS_00db0590(i, m) {} }; struct BY_00db0590 : BX_00db0590 { virtual void b0(); BY_00db0590(const In_00db0590& i, Mg_00db0590* m) : BX_00db0590(i, m) {} }; 
hkReferencedObject_00db0590* f_00db0590(const Cd_00db0590& a, const Cd_00db0590& b, const In_00db0590& i, Mg_00db0590* m) { if (!m) return new BY_00db0590(i, m); switch (i.m_64->ge(a, b, i)) { case T0: case T2: return new BS_00db0590(i, m); case T1: return new SA_00db0590(a, b, i, m); default: return 0; } }
// as ._Z10f_00db0590RK11Cd_00db0590S1_RK11In_00db0590P11Mg_00db0590 00db0590
