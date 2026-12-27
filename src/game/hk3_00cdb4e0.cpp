// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdb4e0 { char m_bool; hkBool_00cdb4e0() {} hkBool_00cdb4e0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdb4e0 { int m_finishing; };
struct hkThreadMemory_00cdb4e0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdb4e0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdb4e0 {  virtual ~hkBaseObject_00cdb4e0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdb4e0 : hkBaseObject_00cdb4e0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cdb4e0() { m_referenceCount = 1; } 
    hkReferencedObject_00cdb4e0(hkFinishLoadedObjectFlag_00cdb4e0) {}
    virtual ~hkReferencedObject_00cdb4e0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdb4e0* b = static_cast<hkReferencedObject_00cdb4e0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdb4e0* b = static_cast<hkReferencedObject_00cdb4e0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdb4e0> struct hkArray_00cdb4e0 { T_00cdb4e0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdb4e0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdb4e0(hkFinishLoadedObjectFlag_00cdb4e0) {}
  ~hkArray_00cdb4e0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdb4e0), 24); }
  T_00cdb4e0& operator[](int i) { return m_data[i]; } const T_00cdb4e0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdb4e0* begin() { return m_data; }
  void pushBack(const T_00cdb4e0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdb4e0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00cdb4e0; typedef void (*Df)(Cl_00cdb4e0* c); struct Vn_00cdb4e0 { u32 z[2]; Df m_8; }; struct M1_00cdb4e0 { u32 g(Cl_00cdb4e0* c, u32 d) const __asm__("fn_00cb88d8"); u32 fi(Cl_00cdb4e0* c) const __asm__("fn_00cb8954"); void rm(u32 i) __asm__("fn_00cb8570"); u32 gx(Cl_00cdb4e0* c) const { const u32 d = 0; return g(c, d); } u32 gd(Cl_00cdb4e0* c) const { return g(c, 0); } void rx(Cl_00cdb4e0* c) { rm(fi(c)); } }; struct M2_00cdb4e0 { Vn_00cdb4e0* g(u32 c, int d) __asm__("fn_01056a54"); }; struct PR_00cdb4e0 { u32 z[2]; Cl_00cdb4e0* m_8; u32 y; M1_00cdb4e0 m_16; u32 x[2]; M2_00cdb4e0 m_28; void rm(Cl_00cdb4e0* c); u32 ga(const Cl_00cdb4e0* c) { return m_16.g(const_cast<Cl_00cdb4e0*>(c), 0); } };
void PR_00cdb4e0::rm(Cl_00cdb4e0* c) { const u32 k = m_16.gx(c); if (k) { Vn_00cdb4e0* v = m_28.g(k, 0); if (v->m_8) v->m_8(c); if (m_8 == c) m_8 = 0; m_16.rx(c); } }
// as ._ZN11PR_00cdb4e02rmEP11Cl_00cdb4e0 00cdb4e0
