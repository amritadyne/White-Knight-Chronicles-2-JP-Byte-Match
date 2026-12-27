// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e51678 { char m_bool; hkBool_00e51678() {} hkBool_00e51678(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e51678 { int m_finishing; };
struct hkThreadMemory_00e51678 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e51678* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e51678 { hkBaseObject_00e51678() {} virtual ~hkBaseObject_00e51678() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e51678 : hkBaseObject_00e51678 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e51678() : m_referenceCount(1) {} 
    hkReferencedObject_00e51678(hkFinishLoadedObjectFlag_00e51678) {}
    virtual ~hkReferencedObject_00e51678() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e51678* b = static_cast<hkReferencedObject_00e51678*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e51678* b = static_cast<hkReferencedObject_00e51678*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e51678> struct hkArray_00e51678 { T_00e51678* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e51678() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e51678(hkFinishLoadedObjectFlag_00e51678) {}
  ~hkArray_00e51678() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e51678), 24); }
  T_00e51678& operator[](int i) { return m_data[i]; } const T_00e51678& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e51678* begin() { return m_data; }
  void pushBack(const T_00e51678& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e51678)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00e51678 { u32 z; }; struct Bd_00e51678 { u8 z[516]; u16 m_516; }; struct Co_00e51678 { u32 z[4]; void* m_16; }; struct Pi_00e51678 { u8 a, b, c, d; u8 m_4, m_5, m_6, m_7; void in() { m_4 = 0; m_6 = 0; m_5 = 0; m_7 = 1; } }; struct Pr_00e51678 { u32 z[2]; Pi_00e51678 m_8; }; struct Rm_00e51678; struct Ev_00e51678 { Cl_00e51678* a; Cl_00e51678* b; void* m_8; u32 x; void* g; void* h; Pr_00e51678* q; float p; u32 st; Rm_00e51678* m; void* c; Co_00e51678* d; float f; Ev_00e51678(Cl_00e51678* a_, Cl_00e51678* b_, void* g_, void* h_, Pr_00e51678* q_, float p_, Rm_00e51678* m_, void* c_, Co_00e51678* d_, float f_) : a(a_), b(b_), m_8(0), g(g_), h(h_), q(q_), p(p_), m(m_), c(c_), d(d_), f(f_), st(0) {} }; struct Wd_00e51678; extern "C" { void fn_00e3a6e8(Wd_00e51678* w, Ev_00e51678& e); void fn_00dfc668(Bd_00e51678* b, Ev_00e51678& e); } struct Rm_00e51678 : hkReferencedObject_00e51678 { u32 y; Wd_00e51678* m_12; Bd_00e51678* m_16; Bd_00e51678* m_20; virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void rm(void* k, Pr_00e51678& q); u32 ad(Cl_00e51678* a, Cl_00e51678* b, void* c, Co_00e51678* d, float f, void* g, void* h, float& p, Pr_00e51678& q); }; u32 Rm_00e51678::ad(Cl_00e51678* a, Cl_00e51678* b, void* c, Co_00e51678* d, float f, void* g, void* h, float& p, Pr_00e51678& q) { q.m_8.in(); Bd_00e51678* x = m_16; Bd_00e51678* y = m_20; Ev_00e51678 e(a, b, g, h, &q, p, this, c, d, f); fn_00e3a6e8(m_12, e); if (x->m_516) fn_00dfc668(x, e); if (y->m_516) fn_00dfc668(y, e); if (e.st == 1) { rm(d->m_16, q); } else { p = e.p; } return e.st; }
// as ._ZN11Rm_00e516782adEP11Cl_00e51678S1_PvP11Co_00e51678fS2_S2_RfR11Pr_00e51678 00e51678
