// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e423d0 { char m_bool; hkBool_00e423d0() {} hkBool_00e423d0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e423d0 { int m_finishing; };
struct hkThreadMemory_00e423d0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e423d0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e423d0 {  virtual ~hkBaseObject_00e423d0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e423d0 : hkBaseObject_00e423d0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e423d0() { m_referenceCount = 1; } 
    hkReferencedObject_00e423d0(hkFinishLoadedObjectFlag_00e423d0) {}
    virtual ~hkReferencedObject_00e423d0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e423d0* b = static_cast<hkReferencedObject_00e423d0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e423d0* b = static_cast<hkReferencedObject_00e423d0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e423d0> struct hkArray_00e423d0 { T_00e423d0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e423d0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e423d0(hkFinishLoadedObjectFlag_00e423d0) {}
  ~hkArray_00e423d0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e423d0), 24); }
  T_00e423d0& operator[](int i) { return m_data[i]; } const T_00e423d0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e423d0* begin() { return m_data; }
  void pushBack(const T_00e423d0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e423d0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Tm_00e423d0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* al(int n); virtual void fr(void* p); int z[3]; char* m_16; int y; char* m_24; char* m_28; void dc(void* p, int n, int k) __asm__("fn_00c8f930"); char* gt(int n) { char* r = m_16; char* e = r + n; if ((u32)m_28 < (u32)e) return (char*)al(n); m_16 = e; return r; } void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(m_24); } }; extern __thread Tm_00e423d0* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); struct Ph_00e423d0 { u32 z[4]; struct Cl_00e423d0 { void* m_0; u32 y[4]; u32 m_20; } m_16; }; struct Wd_00e423d0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void rm(Ph_00e423d0** p, int n, struct Si_00e423d0* s, int k); }; struct Pr_00e423d0 { u32 a, b; }; struct Ar_00e423d0 { Pr_00e423d0* d; int n; int c; void rel() { if (c >= 0) tls_m->dc(d, c * 8, 24); } Ar_00e423d0() { d = 0; n = 0; c = 0x80000000; } ~Ar_00e423d0() { if (c >= 0) tls_m->dc(d, c * 8, 24); } }; struct La_00e423d0 : Ar_00e423d0 { Pr_00e423d0* s; La_00e423d0(int k) { Pr_00e423d0* q = (Pr_00e423d0*)tls_m->gt((k * 8 + 16) & ~15); d = q; s = q; c = k | 0x80000000; } ~La_00e423d0() { tls_m->rl(s); } }; struct Bp_00e423d0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void ro(u32* h, La_00e423d0& o); }; extern "C" void fn_01056c44(void* f, Pr_00e423d0* p, int n); struct Si_00e423d0 { u32 z[2]; Wd_00e423d0* m_8; u32 y[18]; Bp_00e423d0* m_84; u32 x[2]; void* m_96; u32 w[189]; int m_856; void rp(Ph_00e423d0* p); };
void Si_00e423d0::rp(Ph_00e423d0* p) { Ph_00e423d0::Cl_00e423d0& c = p->m_16; if (c.m_0) { m_8->rm(&p, 1, this, 1); La_00e423d0 a(m_856); m_84->ro(&c.m_20, a); if (a.n > 0) fn_01056c44(m_96, a.d, a.n); } }
// as ._ZN11Si_00e423d02rpEP11Ph_00e423d0 00e423d0
