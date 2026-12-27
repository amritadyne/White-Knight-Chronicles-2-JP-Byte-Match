// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e582a0 { char m_bool; hkBool_00e582a0() {} hkBool_00e582a0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e582a0 { int m_finishing; };
struct hkThreadMemory_00e582a0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e582a0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e582a0 { hkBaseObject_00e582a0() {} virtual ~hkBaseObject_00e582a0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e582a0 : hkBaseObject_00e582a0 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e582a0() : m_referenceCount(1) {} hkReferencedObject_00e582a0(const hkReferencedObject_00e582a0&) { m_referenceCount = 1; }
    hkReferencedObject_00e582a0(hkFinishLoadedObjectFlag_00e582a0) {}
    virtual ~hkReferencedObject_00e582a0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e582a0* b = static_cast<hkReferencedObject_00e582a0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e582a0* b = static_cast<hkReferencedObject_00e582a0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e582a0> struct hkArray_00e582a0 { T_00e582a0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e582a0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e582a0(hkFinishLoadedObjectFlag_00e582a0) {}
  ~hkArray_00e582a0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e582a0), 24); }
  T_00e582a0& operator[](int i) { return m_data[i]; } const T_00e582a0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e582a0* begin() { return m_data; }
  void pushBack(const T_00e582a0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e582a0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct __attribute__((aligned(16))) Q4_00e582a0 { V4 q; }; struct Ar_00e582a0 { Q4_00e582a0* d; int n; int c; void operator=(const Ar_00e582a0& o) { const int m = c & 0x3fffffff; if (m < o.n) { if (c >= 0) TM->deallocateChunk(d, m * sizeof(Q4_00e582a0), 24); d = (Q4_00e582a0*)TM->allocateChunk(o.n * sizeof(Q4_00e582a0), 24); c = o.n | (c & 0x40000000); } const int k = o.n; n = k; Q4_00e582a0* p = d; const Q4_00e582a0* s = o.d; for (int i = 0; i < k; i++) p[i].q = s[i].q; } }; struct PC_00e582a0 { u32 z[8]; Ar_00e582a0 m_32; void g(Ar_00e582a0& a) const; };
void PC_00e582a0::g(Ar_00e582a0& a) const { a = m_32; }
// as ._ZNK11PC_00e582a01gER11Ar_00e582a0 00e582a0
