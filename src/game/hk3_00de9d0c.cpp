// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de9d0c { char m_bool; hkBool_00de9d0c() {} hkBool_00de9d0c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de9d0c { int m_finishing; };
struct hkThreadMemory_00de9d0c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de9d0c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de9d0c { hkBaseObject_00de9d0c() { }  hkBaseObject_00de9d0c(int) {} virtual ~hkBaseObject_00de9d0c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de9d0c : hkBaseObject_00de9d0c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de9d0c() { m_referenceCount = 1; } hkReferencedObject_00de9d0c(const hkReferencedObject_00de9d0c&) { m_referenceCount = 1; }
    hkReferencedObject_00de9d0c(hkFinishLoadedObjectFlag_00de9d0c) {}
    virtual ~hkReferencedObject_00de9d0c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de9d0c* b = static_cast<hkReferencedObject_00de9d0c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de9d0c* b = static_cast<hkReferencedObject_00de9d0c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de9d0c> struct hkArray_00de9d0c { T_00de9d0c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de9d0c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de9d0c(hkFinishLoadedObjectFlag_00de9d0c) {}
  ~hkArray_00de9d0c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de9d0c), 24); }
  T_00de9d0c& operator[](int i) { return m_data[i]; } const T_00de9d0c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de9d0c* begin() { return m_data; }
  void pushBack(const T_00de9d0c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de9d0c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_00c924ac(); void fn_00c918a4(); } struct Md_00de9d0c { u32 m_0; u16 m_4; short m_6; void in() { m_4 = 0; m_6 = -32768; m_0 = 0; } }; struct En_00de9d0c; struct Dt_00de9d0c; struct CI_00de9d0c : hkReferencedObject_00de9d0c { void* m_8; hkReferencedObject_00de9d0c* m_12; void* m_16; hkReferencedObject_00de9d0c* m_20; hkReferencedObject_00de9d0c* m_24; u8 m_28; hkBool_00de9d0c m_29, m_30; u8 y; Md_00de9d0c m_32; void* m_40; void* m_44; void* m_48; int m_52; CI_00de9d0c(hkReferencedObject_00de9d0c* a, hkReferencedObject_00de9d0c* b, hkReferencedObject_00de9d0c* d, u8 p); virtual ~CI_00de9d0c(); };
CI_00de9d0c::CI_00de9d0c(hkReferencedObject_00de9d0c* a, hkReferencedObject_00de9d0c* b, hkReferencedObject_00de9d0c* d, u8 p)  { m_12 = d; m_28 = p; m_29 = true; m_8 = 0; m_30 = false; m_32.in(); m_20 = a; m_24 = b; m_52 = -16; m_40 = 0; m_44 = 0; m_48 = 0; m_16 = 0; fn_00c924ac(); m_20->addReference(); if (m_24) m_24->addReference(); m_12->addReference(); fn_00c918a4(); }
// as ._ZN11CI_00de9d0cC2EP27hkReferencedObject_00de9d0cS1_S1_h 00de9d0c
