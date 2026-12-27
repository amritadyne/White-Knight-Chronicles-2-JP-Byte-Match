// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e6b638 { char m_bool; hkBool_00e6b638() {} hkBool_00e6b638(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e6b638 { int m_finishing; };
struct hkThreadMemory_00e6b638 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e6b638* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e6b638 {  virtual ~hkBaseObject_00e6b638() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e6b638 : hkBaseObject_00e6b638 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e6b638() { m_referenceCount = 1; } 
    hkReferencedObject_00e6b638(hkFinishLoadedObjectFlag_00e6b638) {}
    virtual ~hkReferencedObject_00e6b638() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e6b638* b = static_cast<hkReferencedObject_00e6b638*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e6b638* b = static_cast<hkReferencedObject_00e6b638*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e6b638> struct hkArray_00e6b638 { T_00e6b638* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e6b638() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e6b638(hkFinishLoadedObjectFlag_00e6b638) {}
  ~hkArray_00e6b638() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e6b638), 24); }
  T_00e6b638& operator[](int i) { return m_data[i]; } const T_00e6b638& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e6b638* begin() { return m_data; }
  void pushBack(const T_00e6b638& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e6b638)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct In_00e6b638; struct Cb_00e6b638 { u32 a; }; struct Ag_00e6b638 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void p(const Cb_00e6b638& a, const Cb_00e6b638* b, const In_00e6b638& i, void* c); }; struct Pr_00e6b638 { Ag_00e6b638* a; Cb_00e6b638* b; }; struct Wd_00e6b638 { u32 z[29]; const In_00e6b638* m_116; }; struct CP_00e6b638 { u32 z[2]; Wd_00e6b638* m_8; u32 y; Cb_00e6b638 m_16; u32 x[79]; hkArray_00e6b638<Pr_00e6b638> m_336; void q(void* c, const In_00e6b638* i); };
void CP_00e6b638::q(void* c, const In_00e6b638* i) { if (!i) i = m_8->m_116; for (int k = m_336.getSize() - 1; k >= 0; k--) { Pr_00e6b638& p = m_336[k]; p.a->p(m_16, p.b, *i, c); } }
// as ._ZN11CP_00e6b6381qEPvPK11In_00e6b638 00e6b638
