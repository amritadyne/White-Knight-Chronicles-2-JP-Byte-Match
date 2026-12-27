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
struct Cb; struct In; struct Mg; struct Sh { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void ov(const Cb* a, const Cb* b, const In& i); u32 z[2]; int m_12; }; struct Cb { Sh* m_0; u32 z[2]; const Cb* m_12; }; static inline const Cb* rt(const Cb* c) { while (c->m_12) c = c->m_12; return c; } struct Ag { virtual void v0(); virtual void v1(); u16 m_4, m_6; Mg* m_8; Ag(Mg* m) : m_6(1), m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { Ag* b = (Ag*)TM->allocateChunk(n, 32); b->m_4 = (u16)n; return b; } }; struct Pa_L0 : Ag { template <class A0> Pa_L0(A0 a0) : Ag(a0) {} template <class A0, class A1> Pa_L0(A0 a0, A1 a1) : Ag(a0, a1) {} template <class A0, class A1, class A2> Pa_L0(A0 a0, A1 a1, A2 a2) : Ag(a0, a1, a2) {} template <class A0, class A1, class A2, class A3> Pa_L0(A0 a0, A1 a1, A2 a2, A3 a3) : Ag(a0, a1, a2, a3) {} template <class A0, class A1, class A2, class A3, class A4> Pa_L0(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4) : Ag(a0, a1, a2, a3, a4) {} template <class A0, class A1, class A2, class A3, class A4, class A5> Pa_L0(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4, A5 a5) : Ag(a0, a1, a2, a3, a4, a5) {} }; struct Pa : Pa_L0 { const Cb* m_12; const Cb* m_16; Sh* m_20; Sh* m_24; int m_28, m_32; Pa(const Cb* a, const Cb* b, const In& i, Mg* m) : Pa_L0(m) { m_12 = rt(a); m_16 = rt(b); m_28 = a->m_0->m_12; m_32 = b->m_0->m_12; if (m_28 == 29) { Sh* s = a->m_0; s->ov(rt(a), rt(b), i); m_20 = s; } if (m_32 == 29) { Sh* s = b->m_0; s->ov(rt(b), rt(a), i); m_24 = s; } } virtual void v0(); };
Ag* f(const Cb* a, const Cb* b, const In* i, Mg* m) { return new Pa(a, b, *i, m); }
// as ._Z1fPK2CbS1_PK2InP2Mg 00dd0268