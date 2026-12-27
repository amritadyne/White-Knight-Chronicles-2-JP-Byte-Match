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
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct Mg; struct Sh { u32 z[5]; u8* m_20; }; struct Sb { u32 z[9]; int m_36; }; struct Cd { const Sh* m_0; }; struct BA : hkReferencedObject { u32 z[14]; BA(Mg* m) __asm__("._ZN14hkpBvTreeAgentC1EP13hkpContactMgr");  static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual ~BA(); virtual void a0(); }; struct MA : BA { MA(Mg* m) : BA(m) {} virtual void a0(); }; struct MB_L0 : BA { template <class A0> MB_L0(A0 a0) : BA(a0) {} template <class A0, class A1> MB_L0(A0 a0, A1 a1) : BA(a0, a1) {} template <class A0, class A1, class A2> MB_L0(A0 a0, A1 a1, A2 a2) : BA(a0, a1, a2) {} template <class A0, class A1, class A2, class A3> MB_L0(A0 a0, A1 a1, A2 a2, A3 a3) : BA(a0, a1, a2, a3) {} template <class A0, class A1, class A2, class A3, class A4> MB_L0(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4) : BA(a0, a1, a2, a3, a4) {} template <class A0, class A1, class A2, class A3, class A4, class A5> MB_L0(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4, A5 a5) : BA(a0, a1, a2, a3, a4, a5) {} }; struct MB_L1 : MB_L0 { template <class A0> MB_L1(A0 a0) : MB_L0(a0) {} template <class A0, class A1> MB_L1(A0 a0, A1 a1) : MB_L0(a0, a1) {} template <class A0, class A1, class A2> MB_L1(A0 a0, A1 a1, A2 a2) : MB_L0(a0, a1, a2) {} template <class A0, class A1, class A2, class A3> MB_L1(A0 a0, A1 a1, A2 a2, A3 a3) : MB_L0(a0, a1, a2, a3) {} template <class A0, class A1, class A2, class A3, class A4> MB_L1(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4) : MB_L0(a0, a1, a2, a3, a4) {} template <class A0, class A1, class A2, class A3, class A4, class A5> MB_L1(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4, A5 a5) : MB_L0(a0, a1, a2, a3, a4, a5) {} }; struct MB : MB_L1 { MB(Mg* m) : MB_L1(m) {} virtual void a0(); }; static inline int k(const Cd& c) { return ((const Sb*)c.m_0->m_20)->m_36; }
void* f(const Cd& a, const Cd& b, const void*, Mg* m) { const Sb* y = (const Sb*)b.m_0->m_20; const Sb* x = (const Sb*)a.m_0->m_20; if (x->m_36 < y->m_36) return new MA(m); return new MB(m); }
// as ._Z1fRK2CdS1_PKvP2Mg 00dae5a0