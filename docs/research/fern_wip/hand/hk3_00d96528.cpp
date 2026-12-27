// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d96528 { char m_bool; hkBool_00d96528() {} hkBool_00d96528(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d96528 { int m_finishing; };
struct hkThreadMemory_00d96528 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d96528* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d96528 {  virtual ~hkBaseObject_00d96528() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d96528 : hkBaseObject_00d96528 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d96528() : m_referenceCount(1) {} hkReferencedObject_00d96528(const hkReferencedObject_00d96528&) { m_referenceCount = 1; }
    hkReferencedObject_00d96528(hkFinishLoadedObjectFlag_00d96528) {}
    virtual ~hkReferencedObject_00d96528() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d96528* b = static_cast<hkReferencedObject_00d96528*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d96528* b = static_cast<hkReferencedObject_00d96528*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d96528> struct hkArray_00d96528 { T_00d96528* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d96528() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d96528(hkFinishLoadedObjectFlag_00d96528) {}
  ~hkArray_00d96528() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d96528), 24); }
  T_00d96528& operator[](int i) { return m_data[i]; } const T_00d96528& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d96528* begin() { return m_data; }
  void pushBack(const T_00d96528& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d96528)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sp_00d96528 { u8 z[17]; u8 m_17; u8 y[38]; }; struct Sh_00d96528 : hkReferencedObject_00d96528 { u32 m_8; u32 m_12; Sh_00d96528(hkFinishLoadedObjectFlag_00d96528 f) : hkReferencedObject_00d96528(f) { if (f.m_finishing) m_12 = 0; } virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); }; struct Ct_00d96528 { u8 m_4, m_5; Ct_00d96528() {} virtual void c0(); virtual void c1(); virtual void c2(); virtual void c3(); virtual void c4(); }; struct SC_00d96528 : Sh_00d96528, Ct_00d96528 { u32 x; u32 xx; SC_00d96528(hkFinishLoadedObjectFlag_00d96528 f) : Sh_00d96528(f) { if (f.m_finishing) { m_12 = 7; m_5 = 3; } }  }; struct MS_00d96528 : SC_00d96528 { u32 y[5]; struct Sa_00d96528 { Sp_00d96528* m_data; int m_size; int c; Sp_00d96528& operator[](int i) { return m_data[i]; } } m_52; MS_00d96528(hkFinishLoadedObjectFlag_00d96528 f); virtual void l0(); virtual void l1(); virtual void l2(); virtual void l3(); virtual void l4(); }; MS_00d96528::MS_00d96528(hkFinishLoadedObjectFlag_00d96528 f) : SC_00d96528(f) { if (f.m_finishing) { Sa_00d96528& a = m_52; for (int i = 0; i < a.m_size; i++) { Sp_00d96528& s = a[i]; if (!s.m_17) s.m_17 = 1; } m_12 = 23; } }
// as ._ZN11MS_00d96528C1E33hkFinishLoadedObjectFlag_00d96528 00d96528
