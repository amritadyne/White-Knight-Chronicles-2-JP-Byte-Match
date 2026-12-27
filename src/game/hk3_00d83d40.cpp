// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d83d40 { char m_bool; hkBool_00d83d40() {} hkBool_00d83d40(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d83d40 { int m_finishing; };
struct hkThreadMemory_00d83d40 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d83d40* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d83d40 { hkBaseObject_00d83d40() {} virtual ~hkBaseObject_00d83d40() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d83d40 : hkBaseObject_00d83d40 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d83d40() : m_referenceCount(1) {} 
    hkReferencedObject_00d83d40(hkFinishLoadedObjectFlag_00d83d40) {}
    virtual ~hkReferencedObject_00d83d40() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d83d40* b = static_cast<hkReferencedObject_00d83d40*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d83d40* b = static_cast<hkReferencedObject_00d83d40*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d83d40> struct hkArray_00d83d40 { T_00d83d40* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d83d40() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d83d40(hkFinishLoadedObjectFlag_00d83d40) {}
  ~hkArray_00d83d40() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d83d40), 24); }
  T_00d83d40& operator[](int i) { return m_data[i]; } const T_00d83d40& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d83d40* begin() { return m_data; }
  void pushBack(const T_00d83d40& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d83d40)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct La_00d83d40 { virtual ~La_00d83d40() {} virtual void l0(); }; struct Lz_00d83d40 { u32 z8[2]; };
struct Sh_00d83d40 : hkReferencedObject_00d83d40, Lz_00d83d40 { virtual void h0(); };
struct SC_00d83d40 : Sh_00d83d40, La_00d83d40 { u32 z20[40]; virtual void c0(); virtual void c1(); virtual void c2(); virtual void c3(); virtual void c4(); virtual void c5(); virtual void c6(); virtual void c7(); virtual void c8(); virtual void c9(); virtual void c10(); virtual void c11(); virtual void c12(); virtual void c13(); };
struct Sq_00d83d40 { u32 z[5]; hkReferencedObject_00d83d40** m_20; int m_24; u16 m_28; hkBool_00d83d40 m_30; u32 z32[8]; ~Sq_00d83d40() { for (int i = 0; i < m_24; i++) m_20[i]->removeReference(); if (m_30) TM->deallocateChunk(m_20, m_24 * sizeof(void*), 40); }  void un() { for (int i = 0; i < m_24; ++i) m_20[i]->removeReference(); if (m_30) TM->deallocateChunk(m_20, m_24 * 4, 40); } };
struct EM_00d83d40 : SC_00d83d40 { void* m_180; int m_n1; hkBool_00d83d40 m_188, m_189; Sq_00d83d40* m_192; int m_n2; hkArray_00d83d40<u16> m_200; virtual ~EM_00d83d40(); virtual void m0(); void in() {  } };
EM_00d83d40::~EM_00d83d40() { for (int i = 0; i < m_n2; i++) { Sq_00d83d40& s = m_192[i]; s.~Sq_00d83d40(); } if (m_188) TM->freeStack(m_180); if (m_189) TM->freeStack(m_192); }
// as ._ZN11EM_00d83d40D1Ev 00d83d40
// as ._ZN11EM_00d83d40D2Ev 00d84788
