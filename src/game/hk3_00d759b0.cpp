// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d759b0 { char m_bool; hkBool_00d759b0() {} hkBool_00d759b0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d759b0 { int m_finishing; };
struct hkThreadMemory_00d759b0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d759b0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d759b0 {  virtual ~hkBaseObject_00d759b0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d759b0 : hkBaseObject_00d759b0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d759b0() { m_referenceCount = 1; } 
    hkReferencedObject_00d759b0(hkFinishLoadedObjectFlag_00d759b0) {}
    virtual ~hkReferencedObject_00d759b0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d759b0* b = static_cast<hkReferencedObject_00d759b0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d759b0* b = static_cast<hkReferencedObject_00d759b0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d759b0> struct hkArray_00d759b0 { T_00d759b0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d759b0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d759b0(hkFinishLoadedObjectFlag_00d759b0) {}
  ~hkArray_00d759b0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d759b0), 24); }
  T_00d759b0& operator[](int i) { return m_data[i]; } const T_00d759b0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d759b0* begin() { return m_data; }
  void pushBack(const T_00d759b0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d759b0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct B0_00d759b0 { virtual ~B0_00d759b0() {} }; struct RO_00d759b0 : B0_00d759b0 { u16 size; s16 refs; void rr() const __asm__("fn_00c922e8"); void ar() const __asm__("fn_00c91ca4"); void operator delete(void* p) { TM->deallocateChunk(p, ((RO_00d759b0*)p)->size, 27); } }; template <class T_00d759b0> struct Hk_00d759b0 { T_00d759b0* d; int n; int cap; int sz() const { return n; } T_00d759b0& operator[](int i) { return d[i]; } ~Hk_00d759b0() { if (cap >= 0) TM->deallocateChunk(d, (cap & 0x3fffffff) * sizeof(T_00d759b0), 24); } }; struct E2_00d759b0 { RO_00d759b0* a; RO_00d759b0* b; u32 y[6]; }; struct C2x_00d759b0 : RO_00d759b0 {  virtual ~C2x_00d759b0() {} }; struct MM_00d759b0 : C2x_00d759b0 { Hk_00d759b0<E2_00d759b0> m_8; Hk_00d759b0<u16> m_20; Hk_00d759b0<u32> m_32; virtual ~MM_00d759b0(); };
MM_00d759b0::~MM_00d759b0() { const int n = m_8.sz(); for (int i = 0; i < n; i++) { E2_00d759b0& e = m_8[i]; e.a->rr(); if (e.b) e.b->rr(); } }
// as ._ZN11MM_00d759b0D1Ev 00d759b0
