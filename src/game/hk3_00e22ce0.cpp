// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e22ce0 { char m_bool; hkBool_00e22ce0() {} hkBool_00e22ce0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e22ce0 { int m_finishing; };
struct hkThreadMemory_00e22ce0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e22ce0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e22ce0 {  virtual ~hkBaseObject_00e22ce0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e22ce0 : hkBaseObject_00e22ce0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e22ce0() { m_referenceCount = 1; } 
    hkReferencedObject_00e22ce0(hkFinishLoadedObjectFlag_00e22ce0) {}
    virtual ~hkReferencedObject_00e22ce0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e22ce0* b = static_cast<hkReferencedObject_00e22ce0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e22ce0* b = static_cast<hkReferencedObject_00e22ce0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e22ce0> struct hkArray_00e22ce0 { T_00e22ce0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e22ce0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e22ce0(hkFinishLoadedObjectFlag_00e22ce0) {}
  ~hkArray_00e22ce0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e22ce0), 24); }
  T_00e22ce0& operator[](int i) { return m_data[i]; } const T_00e22ce0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e22ce0* begin() { return m_data; }
  void pushBack(const T_00e22ce0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e22ce0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum SR { A, B, C, D, E = 8 }; struct SM_00e22ce0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void a(); virtual void b(); virtual void c(); u32 z[9]; SR m_40; SR s(); };
SR SM_00e22ce0::s() { if (m_40 == A || m_40 == B) a(); if (m_40 == A || m_40 == C) b(); if (m_40 == A || m_40 == D) c(); return m_40; }
// as ._ZN11SM_00e22ce01sEv 00e22ce0
