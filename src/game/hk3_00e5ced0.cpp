// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e5ced0 { char m_bool; hkBool_00e5ced0() {} hkBool_00e5ced0(bool b) { m_bool = b; } void operator=(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e5ced0 { int m_finishing; };
struct hkThreadMemory_00e5ced0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e5ced0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e5ced0 { hkBaseObject_00e5ced0() { }  hkBaseObject_00e5ced0(int) {} virtual ~hkBaseObject_00e5ced0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e5ced0 : hkBaseObject_00e5ced0 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e5ced0() { m_referenceCount = 1; } hkReferencedObject_00e5ced0(const hkReferencedObject_00e5ced0&) { m_referenceCount = 1; }
    hkReferencedObject_00e5ced0(hkFinishLoadedObjectFlag_00e5ced0) {}
    virtual ~hkReferencedObject_00e5ced0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e5ced0* b = static_cast<hkReferencedObject_00e5ced0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e5ced0* b = static_cast<hkReferencedObject_00e5ced0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e5ced0> struct hkArray_00e5ced0 { T_00e5ced0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e5ced0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e5ced0(hkFinishLoadedObjectFlag_00e5ced0) {}
  ~hkArray_00e5ced0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e5ced0), 24); }
  T_00e5ced0& operator[](int i) { return m_data[i]; } const T_00e5ced0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e5ced0* begin() { return m_data; }
  void pushBack(const T_00e5ced0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e5ced0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct RI_00e5ced0 { int a, b; }; struct CD_00e5ced0 : hkReferencedObject_00e5ced0 { u32 m_ud; CD_00e5ced0() { m_ud = 0; } virtual void g0(); virtual void g1(); virtual void g2(); virtual void g3(); virtual void g4(); virtual void g5(); virtual void gri(int w, RI_00e5ced0& o) const; };
struct At_00e5ced0 { u16 m_type; At_00e5ced0(int t) : m_type(t) {} }; struct Br_00e5ced0 : At_00e5ced0 { void* f; CD_00e5ced0* d; Br_00e5ced0() : At_00e5ced0(1) {} void init(CD_00e5ced0* d) __asm__("fn_00e551d4"); };
struct BK_00e5ced0 : CD_00e5ced0 { struct Ats_00e5ced0 { Br_00e5ced0 m_b;  } m_at; CD_00e5ced0* m_d; u16 m_s, m_r; float m_l; hkBool_00e5ced0 m_36, m_37; BK_00e5ced0(CD_00e5ced0* d); virtual void bk(); };
BK_00e5ced0::BK_00e5ced0(CD_00e5ced0* d)  { m_d = d; m_l = 10.0f; m_36 = false; m_37 = false; m_d->addReference(); RI_00e5ced0 i; m_d->gri(1, i); m_s = i.a; m_r = i.b; m_at.m_b.init(this); }
// as ._ZN11BK_00e5ced0C1EP11CD_00e5ced0 00e5ced0
// as ._ZN11BK_00e5ced0C2EP11CD_00e5ced0 00e5d038
