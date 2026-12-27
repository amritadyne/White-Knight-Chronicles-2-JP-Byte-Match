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
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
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
struct Sh; struct Tr { V4 a[4]; }; struct Cd { const Sh* m_0; u32 m_4; const Tr* m_8; u32 m_12; }; struct Mg; struct In; enum Ty { T0, T1, T2, T3 }; struct Fa { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual Ty ge(const Cd& a, const Cd& b, const In& i); }; struct In { u32 m_0; u32 z[15]; Fa* m_64; }; struct Tf { Tr t; Tf(const Tr& a, const Tr& b) { su(a, b); } void su(const Tr& a, const Tr& b) __asm__("fn_00c89c3c"); }; struct Ca { u32 z[3]; float a; u32 z1[4]; float b; u32 z2[5]; void in(const Sh* a, const Sh* b, const Tf& t) __asm__("fn_00eaff00"); }; struct Ag : hkReferencedObject { void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)TM->allocateChunk(n, 32); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {}  }; struct SA : Ag { u32 z[12]; SA(const Cd& a, const Cd& b, const In& i, Mg* m) __asm__("fn_00db51d0"); }; struct SX : SA { virtual void q0(); SX(const Cd& a, const Cd& b, const In& i, Mg* m) : SA(a, b, i, m) {} }; struct SB : SX { virtual void q0(); SB(const Cd& a, const Cd& b, const In& i, Mg* m) : SX(a, b, i, m) {} }; struct GA : Ag { u32 m_8; Ca m_12; u32 y[12]; GA(const Cd& a, const Cd& b, Mg* m) __asm__("fn_00de8fbc"); }; struct GP : GA { u32 w[3]; virtual void q0(); GP(const Cd& a, const Cd& b, Mg* m) : GA(a, b, m) {} }; struct G0 : GA { virtual void q0(); G0(const Cd& a, const Cd& b, Mg* m) : GA(a, b, m) {} }; struct GL : G0 { u32 m_116; hkBool m_120; u8 m_121; u32 w; virtual void q0(); void ini(const Cd& a, const Cd& b, const Sh* s, const Sh* q) { Tf r(*a.m_8, *b.m_8); m_12.in(s, q, r); } GL(const Cd& a, const Cd& b, const In& i, Mg* m, Ty t) : G0(a, b, m) { m_116 = i.m_0; m_120 = true; m_121 = t; ini(a, b, a.m_0, b.m_0); m_12.b = -1.0f; m_12.a = -1.0f; } };
Ag* f(const Cd& a, const Cd& b, const In& i, Mg* m) { if (!m) return new SB(b, a, i, m); const Ty t = i.m_64->ge(b, a, i); switch (t) { case T1: return new SB(b, a, i, m); case T2: return new GP(a, b, m); case T0: return new GL(a, b, i, m, t); default: return 0; } }
// as ._Z1fRK2CdS1_RK2InP2Mg 00dbd188