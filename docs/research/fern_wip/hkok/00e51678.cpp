// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl { u32 z; }; struct Bd { u8 z[516]; u16 m_516; }; struct Co { u32 z[4]; void* m_16; }; struct Pi { u8 a, b, c, d; u8 m_4, m_5, m_6, m_7; void in() { m_4 = 0; m_6 = 0; m_5 = 0; m_7 = 1; } }; struct Pr { u32 z[2]; Pi m_8; }; struct Rm; struct Ev { Cl* a; Cl* b; void* m_8; u32 x; void* g; void* h; Pr* q; float p; u32 st; Rm* m; void* c; Co* d; float f; Ev(Cl* a_, Cl* b_, void* g_, void* h_, Pr* q_, float p_, Rm* m_, void* c_, Co* d_, float f_) : a(a_), b(b_), m_8(0), g(g_), h(h_), q(q_), p(p_), m(m_), c(c_), d(d_), f(f_), st(0) {} }; struct Wd; extern "C" { void fn_00e3a6e8(Wd* w, Ev& e); void fn_00dfc668(Bd* b, Ev& e); } struct Rm : hkReferencedObject { u32 y; Wd* m_12; Bd* m_16; Bd* m_20; virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void rm(void* k, Pr& q); u32 ad(Cl* a, Cl* b, void* c, Co* d, float f, void* g, void* h, float& p, Pr& q); }; u32 Rm::ad(Cl* a, Cl* b, void* c, Co* d, float f, void* g, void* h, float& p, Pr& q) { q.m_8.in(); Bd* x = m_16; Bd* y = m_20; Ev e(a, b, g, h, &q, p, this, c, d, f); fn_00e3a6e8(m_12, e); if (x->m_516) fn_00dfc668(x, e); if (y->m_516) fn_00dfc668(y, e); if (e.st == 1) { rm(d->m_16, q); } else { p = e.p; } return e.st; }
// as ._ZN2Rm2adEP2ClS1_PvP2CofS2_S2_RfR2Pr 00e51678
