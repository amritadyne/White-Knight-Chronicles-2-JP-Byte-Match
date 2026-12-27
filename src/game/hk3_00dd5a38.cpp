// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd5a38 { char m_bool; hkBool_00dd5a38() {} hkBool_00dd5a38(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd5a38 { int m_finishing; };
struct hkThreadMemory_00dd5a38 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd5a38* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd5a38 {  virtual ~hkBaseObject_00dd5a38() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dd5a38 : hkBaseObject_00dd5a38 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dd5a38() : m_referenceCount(1) {} hkReferencedObject_00dd5a38(const hkReferencedObject_00dd5a38&) { m_referenceCount = 1; }
    hkReferencedObject_00dd5a38(hkFinishLoadedObjectFlag_00dd5a38) {}
    virtual ~hkReferencedObject_00dd5a38() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd5a38* b = static_cast<hkReferencedObject_00dd5a38*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd5a38* b = static_cast<hkReferencedObject_00dd5a38*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd5a38> struct hkArray_00dd5a38 { T_00dd5a38* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd5a38() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd5a38(hkFinishLoadedObjectFlag_00dd5a38) {}
  ~hkArray_00dd5a38() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd5a38), 24); }
  T_00dd5a38& operator[](int i) { return m_data[i]; } const T_00dd5a38& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd5a38* begin() { return m_data; }
  void pushBack(const T_00dd5a38& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd5a38)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct La_00dd5a38 { virtual ~La_00dd5a38() {} virtual void l0(); };
struct Sto_00dd5a38 : hkReferencedObject_00dd5a38 { hkArray_00dd5a38<int> a8, a20, a32, a44, a56, a68, a80; Sto_00dd5a38(hkFinishLoadedObjectFlag_00dd5a38 f) : hkReferencedObject_00dd5a38(f), a8(f), a20(f), a32(f), a44(f), a56(f), a68(f), a80(f) {} virtual void t0(); }; struct Shs_00dd5a38 : hkReferencedObject_00dd5a38 { hkArray_00dd5a38<int> a8, a20, a32, a44; Shs_00dd5a38(hkFinishLoadedObjectFlag_00dd5a38 f) : hkReferencedObject_00dd5a38(f), a8(f), a20(f), a32(f), a44(f) {} virtual void u0(); };
enum ET { E0, E1, E2 }; struct hE_00dd5a38 { s8 v; operator ET() const { return (ET)v; } }; struct eE_00dd5a38 { s8 v; operator int() const { return v; } bool operator==(ET x) const { return ((ET)v) == x; } bool operator!=(ET x) const { return ((ET)v) != x; } }; struct bE_00dd5a38 { u8 v; operator ET() const { return (ET)v; } bool operator==(int x) const { return v == x; } }; struct Sp_00dd5a38 { u8 m_0; bE_00dd5a38 m_1; u16 m_2; void* m_4; u16 m_8, m_10; void* m_12; u32 m_16, m_20; void* m_24; u32 z[9]; void* m_64; u32 z68; eE_00dd5a38 m_72; u8 z73[23]; };
struct Sq_00dd5a38 { u8 m_0; bE_00dd5a38 m_1; u16 m_2; void* m_4; u16 m_8, m_10; void* m_12; u32 z[12]; };
struct Lz_00dd5a38 { u32 z8[2]; };
struct MS_00dd5a38 : hkReferencedObject_00dd5a38, Lz_00dd5a38, La_00dd5a38 { u32 z20[40]; Sp_00dd5a38* m_sp; int m_n1, m_188; Sq_00dd5a38* m_sq; int m_n2, m_200; u32 z204[5]; MS_00dd5a38(hkFinishLoadedObjectFlag_00dd5a38 f) __asm__("fn_00d82d90"); virtual void m0(); virtual void m1(); virtual void m2(); virtual void m3(); virtual void m4(); virtual void m5(); virtual void m6(); virtual void m7(); virtual void m8(); virtual void m9(); virtual void m10(); virtual void m11(); virtual void m12(); virtual void m13(); virtual void m14(); };
struct SM_00dd5a38 : MS_00dd5a38 { hkArray_00dd5a38<Sto_00dd5a38*> m_st; hkArray_00dd5a38<Shs_00dd5a38*> m_ss; SM_00dd5a38(hkFinishLoadedObjectFlag_00dd5a38 f); virtual void s0(); };
SM_00dd5a38::SM_00dd5a38(hkFinishLoadedObjectFlag_00dd5a38 f) : MS_00dd5a38(f), m_st(f), m_ss(f) { if (f.m_finishing) { for (int i = 0; i < m_n1; ++i) { Sp_00dd5a38& p = m_sp[i]; new (m_st[i]) Sto_00dd5a38(f); Sto_00dd5a38& s = *m_st[i]; p.m_24 = s.a8.begin(); if (p.m_72 == E1) p.m_64 = s.a20.begin(); else if (p.m_72 == E2) p.m_64 = s.a32.begin(); else p.m_64 = s.a44.begin(); if (p.m_1 == 1) p.m_4 = s.a56.begin(); else p.m_4 = s.a80.begin(); p.m_12 = s.a68.begin(); } for (int i = 0; i < m_n2; i++) { Sq_00dd5a38& p = m_sq[i]; new (m_ss[i]) Shs_00dd5a38(f); Shs_00dd5a38& s = *m_ss[i]; if (p.m_1 == 1) p.m_4 = s.a20.begin(); else p.m_4 = s.a44.begin(); p.m_12 = s.a32.begin(); } } }
// as ._ZN11SM_00dd5a38C2E33hkFinishLoadedObjectFlag_00dd5a38 00dd5a38
