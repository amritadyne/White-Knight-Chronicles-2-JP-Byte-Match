// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e6b798 { char m_bool; hkBool_00e6b798() {} hkBool_00e6b798(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e6b798 { int m_finishing; };
struct hkThreadMemory_00e6b798 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e6b798* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e6b798 {  virtual ~hkBaseObject_00e6b798() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e6b798 : hkBaseObject_00e6b798 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e6b798() { m_referenceCount = 1; } 
    hkReferencedObject_00e6b798(hkFinishLoadedObjectFlag_00e6b798) {}
    virtual ~hkReferencedObject_00e6b798() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e6b798* b = static_cast<hkReferencedObject_00e6b798*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e6b798* b = static_cast<hkReferencedObject_00e6b798*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e6b798> struct hkArray_00e6b798 { T_00e6b798* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e6b798() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e6b798(hkFinishLoadedObjectFlag_00e6b798) {}
  ~hkArray_00e6b798() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e6b798), 24); }
  T_00e6b798& operator[](int i) { return m_data[i]; } const T_00e6b798& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e6b798* begin() { return m_data; }
  void pushBack(const T_00e6b798& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e6b798)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct In_00e6b798; struct Cb_00e6b798 { u32 a; }; struct Cl_00e6b798 { u32 a; hkBool_00e6b798 m_4; }; struct Ag_00e6b798 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void p(const Cb_00e6b798& a, const Cb_00e6b798* b, const In_00e6b798& i, Cl_00e6b798& c); }; struct Pr_00e6b798 { Ag_00e6b798* a; Cb_00e6b798* b; }; struct Wd_00e6b798 { u32 z[29]; const In_00e6b798* m_116; }; struct CP_00e6b798 { u32 z[2]; Wd_00e6b798* m_8; u32 y; Cb_00e6b798 m_16; u32 x[79]; hkArray_00e6b798<Pr_00e6b798> m_336; void q(Cl_00e6b798* c, const In_00e6b798* i); };
void CP_00e6b798::q(Cl_00e6b798* c, const In_00e6b798* i) { if (!i) i = m_8->m_116; const int n = m_336.getSize(); for (int j = 0; j < n; j++) { Pr_00e6b798& p = m_336[n - 1 - j]; p.a->p(m_16, p.b, *i, *c); if (c->m_4) break; } }
// as ._ZN11CP_00e6b7981qEP11Cl_00e6b798PK11In_00e6b798 00e6b798
