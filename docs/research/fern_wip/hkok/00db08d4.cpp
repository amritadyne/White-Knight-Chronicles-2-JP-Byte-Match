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
struct Cd { const void* m_0; u32 m_4; const void* m_8; u32 m_12; }; struct Mg; struct In; enum Ty { T0, T1, T2, T3 }; struct Fa { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual Ty ge(const Cd& a, const Cd& b, const In& i); }; struct In { u32 m_0; u32 z[15]; Fa* m_64; }; struct Ag : hkReferencedObject { Mg* m_8; Ag(Mg* m) : m_8(m) {} void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)TM->allocateChunk(n, 32); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {}  }; struct SA : hkReferencedObject { u32 z[12]; SA(const Cd& a, const Cd& b, const In& i, Mg* m) __asm__("fn_00db51d0"); void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)TM->allocateChunk(n, 32); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {}  }; struct SX : SA { virtual void q0(); SX(const Cd& a, const Cd& b, const In& i, Mg* m) : SA(a, b, i, m) {} }; struct SB : SX { virtual void q0(); SB(const Cd& a, const Cd& b, const In& i, Mg* m) : SX(a, b, i, m) {} }; static inline V4 zz() { return (V4)vec_splat_u32(0); } struct A3 { void* d; int n; int c; A3() : d(0), n(0), c(0x80000000) {} void in() __asm__("fn_00e7c0b8"); }; struct BS : Ag { u32 m_12; V4 m_16, m_32; A3 m_48; virtual void b0(); BS(const In& i, Mg* m) : Ag(m) { m_12 = i.m_0; const V4 z = {0,0,0,0}; m_16 = z; m_32 = z; m_48.in(); } }; struct BX : BS { virtual void b0(); BX(const In& i, Mg* m) : BS(i, m) {} }; struct BY : BX { virtual void b0(); BY(const In& i, Mg* m) : BX(i, m) {} }; 
hkReferencedObject* f(const Cd& a, const Cd& b, const In& i, Mg* m) { if (!m) return new BY(i, m); switch (i.m_64->ge(b, a, i)) { case T0: case T2: return new BY(i, m); case T1: return new SB(b, a, i, m); default: return 0; } }
// as ._Z1fRK2CdS1_RK2InP2Mg 00db08d4