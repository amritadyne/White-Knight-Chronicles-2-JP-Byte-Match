// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf219c { char m_bool; hkBool_00cf219c() {} hkBool_00cf219c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf219c { int m_finishing; };
struct hkThreadMemory_00cf219c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf219c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf219c {  virtual ~hkBaseObject_00cf219c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00cf219c : hkBaseObject_00cf219c {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00cf219c() : m_referenceCount(1) {} hkReferencedObject_00cf219c(const hkReferencedObject_00cf219c&) { m_referenceCount = 1; }
    hkReferencedObject_00cf219c(hkFinishLoadedObjectFlag_00cf219c) {}
    virtual ~hkReferencedObject_00cf219c() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf219c* b = static_cast<hkReferencedObject_00cf219c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf219c* b = static_cast<hkReferencedObject_00cf219c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf219c> struct hkArray_00cf219c { T_00cf219c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf219c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf219c(hkFinishLoadedObjectFlag_00cf219c) {}
  ~hkArray_00cf219c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf219c), 24); }
  T_00cf219c& operator[](int i) { return m_data[i]; } const T_00cf219c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf219c* begin() { return m_data; }
  void pushBack(const T_00cf219c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf219c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct En_00cf219c; typedef En_00cf219c* EnP;  struct Ar_00cf219c { EnP* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); EnP& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(EnP)); return d[n++]; } void pb(const EnP& v) { if (n == (c & 0x3fffffff)) rs(sizeof(EnP)); d[n] = v; n++; } }; struct SR_00cf219c { u32 z[3]; EnP* m_12; int m_16; int m_20; void g(Ar_00cf219c& a); }; extern "C" void fn_00cf8550(EnP* a, int n);
void SR_00cf219c::g(Ar_00cf219c& a) { if (!m_20) { fn_00cf8550(m_12, m_16); m_20 = 1; } for (int i = 0; m_12[i]; i++) a.ex() = m_12[i]; }
// as ._ZN11SR_00cf219c1gER11Ar_00cf219c 00cf219c
