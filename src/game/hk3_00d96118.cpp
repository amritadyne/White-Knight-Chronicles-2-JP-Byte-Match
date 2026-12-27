// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d96118 { char m_bool; hkBool_00d96118() {} hkBool_00d96118(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d96118 { int m_finishing; };
struct hkThreadMemory_00d96118 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d96118* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d96118 {  virtual ~hkBaseObject_00d96118() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d96118 : hkBaseObject_00d96118 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d96118() { m_referenceCount = 1; } 
    hkReferencedObject_00d96118(hkFinishLoadedObjectFlag_00d96118) {}
    virtual ~hkReferencedObject_00d96118() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d96118* b = static_cast<hkReferencedObject_00d96118*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d96118* b = static_cast<hkReferencedObject_00d96118*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d96118> struct hkArray_00d96118 { T_00d96118* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d96118() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d96118(hkFinishLoadedObjectFlag_00d96118) {}
  ~hkArray_00d96118() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d96118), 24); }
  T_00d96118& operator[](int i) { return m_data[i]; } const T_00d96118& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d96118* begin() { return m_data; }
  void pushBack(const T_00d96118& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d96118)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pt_00d96118 { u8 z[17]; u8 m_17; u8 y[38]; }; struct Bs_00d96118 : hkBaseObject_00d96118 { u16 a, b; Bs_00d96118() {} virtual ~Bs_00d96118() {} }; struct Sh_00d96118 : Bs_00d96118 { u32 m_8; u32 m_12; Sh_00d96118(hkFinishLoadedObjectFlag_00d96118 f)  { if (f.m_finishing) m_12 = 0; } virtual ~Sh_00d96118() {} virtual void s0(); }; struct Co_00d96118 { virtual ~Co_00d96118() {} virtual void c0();  }; struct SC_00d96118 : Sh_00d96118, Co_00d96118 { hkBool_00d96118 m_20; u8 m_21; SC_00d96118(hkFinishLoadedObjectFlag_00d96118 f) : Sh_00d96118(f) { if (f.m_finishing) { m_12 = 7; m_21 = 3; } } virtual ~SC_00d96118() {} virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); }; struct Ar_00d96118 { Pt_00d96118* d; int n; int c; Ar_00d96118(hkFinishLoadedObjectFlag_00d96118) {} }; struct MS_00d96118 : SC_00d96118 { u32 y[7]; Ar_00d96118 m_52; MS_00d96118(hkFinishLoadedObjectFlag_00d96118 f); virtual ~MS_00d96118() {} virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); };
MS_00d96118::MS_00d96118(hkFinishLoadedObjectFlag_00d96118 f) : SC_00d96118(f), m_52(f) { if (f.m_finishing) { Ar_00d96118& a = m_52; for (int i = 0; i < a.n; i++) { Pt_00d96118& p = a.d[i]; if (p.m_17 == 0) p.m_17 = 1; } m_12 = 23; } }
// as ._ZN11MS_00d96118C1E33hkFinishLoadedObjectFlag_00d96118 00d96118
