// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e09f28 { char m_bool; hkBool_00e09f28() {} hkBool_00e09f28(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e09f28 { int m_finishing; };
struct hkThreadMemory_00e09f28 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e09f28* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e09f28 { hkBaseObject_00e09f28() {} virtual ~hkBaseObject_00e09f28() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e09f28 : hkBaseObject_00e09f28 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e09f28() { m_referenceCount = 1; } 
    hkReferencedObject_00e09f28(hkFinishLoadedObjectFlag_00e09f28) {}
    virtual ~hkReferencedObject_00e09f28() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e09f28* b = static_cast<hkReferencedObject_00e09f28*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e09f28* b = static_cast<hkReferencedObject_00e09f28*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e09f28> struct hkArray_00e09f28 { T_00e09f28* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e09f28() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e09f28(hkFinishLoadedObjectFlag_00e09f28) {}
  ~hkArray_00e09f28() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e09f28), 24); }
  T_00e09f28& operator[](int i) { return m_data[i]; } const T_00e09f28& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e09f28* begin() { return m_data; }
  void pushBack(const T_00e09f28& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e09f28)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct __attribute__((aligned(16))) Pf_00e09f28 { float f; }; struct Et_00e09f28; struct Is_00e09f28 { u32 z[18]; Et_00e09f28** m_72; int m_76; }; struct SI_00e09f28 { Pf_00e09f28 a, b, c, d; SI_00e09f28(float s, float e) { const float t = e - s; float u = 0.0f; if (t != 0.0f) u = 1.0f / t; a.f = s; b.f = e; c.f = t; d.f = u; } }; struct Wo_00e09f28; struct Sm_00e09f28 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void rc(Et_00e09f28** e, int n, Wo_00e09f28* w, const SI_00e09f28& s, int m); u32 z[5]; float m_24; }; struct Wo_00e09f28 { u32 z[2]; Sm_00e09f28* m_8; u32 y[7]; hkArray_00e09f28<Is_00e09f28*> m_40, m_52; void fr(); };
void Wo_00e09f28::fr() { for (int i = 0; i < m_40.getSize(); i++) { Is_00e09f28* s = m_40[i]; Et_00e09f28** const e = s->m_72; const int n = s->m_76; SI_00e09f28 x(m_8->m_24, m_8->m_24); m_8->rc(e, n, this, x, 1); } for (int i = 0; i < m_52.getSize(); i++) { Is_00e09f28* s = m_52[i]; Et_00e09f28** const e = s->m_72; const int n = s->m_76; SI_00e09f28 x(m_8->m_24, m_8->m_24); m_8->rc(e, n, this, x, 1); } }
// as ._ZN11Wo_00e09f282frEv 00e09f28
