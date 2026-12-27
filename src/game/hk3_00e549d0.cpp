// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e549d0 { char m_bool; hkBool_00e549d0() {} hkBool_00e549d0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e549d0 { int m_finishing; };
struct hkThreadMemory_00e549d0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e549d0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e549d0 { hkBaseObject_00e549d0() {} virtual ~hkBaseObject_00e549d0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e549d0 : hkBaseObject_00e549d0 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e549d0() : m_referenceCount(1) {} hkReferencedObject_00e549d0(const hkReferencedObject_00e549d0&) { m_referenceCount = 1; }
    hkReferencedObject_00e549d0(hkFinishLoadedObjectFlag_00e549d0) {}
    virtual ~hkReferencedObject_00e549d0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e549d0* b = static_cast<hkReferencedObject_00e549d0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e549d0* b = static_cast<hkReferencedObject_00e549d0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e549d0> struct hkArray_00e549d0 { T_00e549d0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e549d0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e549d0(hkFinishLoadedObjectFlag_00e549d0) {}
  ~hkArray_00e549d0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e549d0), 24); }
  T_00e549d0& operator[](int i) { return m_data[i]; } const T_00e549d0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e549d0* begin() { return m_data; }
  void pushBack(const T_00e549d0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e549d0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CI_00dea398_00e549d0 { u32 z[3]; int m_12; int y; int m_20; int m_24; ~CI_00dea398_00e549d0(); }; struct At_00e549d0 { u16 a, b; u16 m_4; }; struct Mg_00e549d0; extern "C" void fn_00e3f708(Mg_00e549d0* m, CI_00dea398_00e549d0* c, int k); struct D2_00e549d0 : hkReferencedObject_00e549d0 { u32 z; virtual ~D2_00e549d0() {} }; struct Dc_00e549d0 : D2_00e549d0 { hkArray_00e549d0<char> m_12; u32 y[4]; At_00e549d0* m_40; virtual ~Dc_00e549d0() { if (m_40) TM->deallocateChunk(m_40, m_40->b, 4); } }; struct C2_00e549d0 : hkReferencedObject_00e549d0 { u32 z; Mg_00e549d0* m_12; u32 y; virtual ~C2_00e549d0() {} void operator delete(void* p) { hkReferencedObject_00e549d0* b = static_cast<hkReferencedObject_00e549d0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 35); } }; struct Cm_00e549d0 : C2_00e549d0 { Dc_00e549d0 m_20; u32 w; CI_00dea398_00e549d0 m_68; virtual ~Cm_00e549d0(); }; Cm_00e549d0::~Cm_00e549d0() { if (m_20.m_40->m_4) fn_00e3f708(m_12, &m_68, 1); m_68.m_20 = 0; m_68.m_24 = 0; m_68.m_12 = 0; }
// as ._ZN11Cm_00e549d0D0Ev 00e549d0
