// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dea7b8 { char m_bool; hkBool_00dea7b8() {} hkBool_00dea7b8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dea7b8 { int m_finishing; };
struct hkThreadMemory_00dea7b8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dea7b8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dea7b8 { hkBaseObject_00dea7b8() { }  hkBaseObject_00dea7b8(int) {} virtual ~hkBaseObject_00dea7b8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dea7b8 : hkBaseObject_00dea7b8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dea7b8() { m_referenceCount = 1; } 
    hkReferencedObject_00dea7b8(hkFinishLoadedObjectFlag_00dea7b8) {}
    virtual ~hkReferencedObject_00dea7b8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dea7b8* b = static_cast<hkReferencedObject_00dea7b8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dea7b8* b = static_cast<hkReferencedObject_00dea7b8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dea7b8> struct hkArray_00dea7b8 { T_00dea7b8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dea7b8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dea7b8(hkFinishLoadedObjectFlag_00dea7b8) {}
  ~hkArray_00dea7b8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dea7b8), 24); }
  T_00dea7b8& operator[](int i) { return m_data[i]; } const T_00dea7b8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dea7b8* begin() { return m_data; }
  void pushBack(const T_00dea7b8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dea7b8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct RO_00dea7b8 : hkReferencedObject_00dea7b8 { void ar() const __asm__("fn_00c91ca4"); void rr() const __asm__("fn_00c922e8"); }; struct En_00dea7b8 : RO_00dea7b8 {}; struct Da_00dea7b8 : RO_00dea7b8 {}; extern "C" { void fn_00c924ac(); void fn_00c918a4() __asm__("._Z10f_00c918a4v"); Da_00dea7b8* fn_00df0a98(Da_00dea7b8*); } struct Sm_00dea7b8 { void* d; u16 n; u16 c; Sm_00dea7b8() : d(0), n(0), c(0x8000) {} }; struct CI_00dea7b8 : hkReferencedObject_00dea7b8 {  static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dea7b8* b = static_cast<hkReferencedObject_00dea7b8*>(TM->allocateChunk(n, 44)); b->m_memSizeAndFlags = (u16)n; return b; }  void* m_8; Da_00dea7b8* m_12; u32 m_16; En_00dea7b8* m_20; En_00dea7b8* m_24; u8 m_28, m_29, m_30; Sm_00dea7b8 m_32; void* m_40; u32 m_44, m_48; int m_52; CI_00dea7b8(En_00dea7b8* a, En_00dea7b8* b, Da_00dea7b8* d, u8 p); virtual void c0(); CI_00dea7b8* cl(En_00dea7b8* a, En_00dea7b8* b, int k) const; }; inline CI_00dea7b8::CI_00dea7b8(En_00dea7b8* a, En_00dea7b8* b, Da_00dea7b8* d, u8 p) : m_8(0), m_12(d), m_28(p), m_29(1), m_30(0), m_52(-16) { m_20 = a; m_24 = b; m_40 = 0; m_44 = 0; m_48 = 0; m_16 = 0; fn_00c924ac(); m_20->ar(); if (m_24) m_24->ar(); m_12->ar(); fn_00c918a4(); } CI_00dea7b8* CI_00dea7b8::cl(En_00dea7b8* a, En_00dea7b8* b, int k) const { if (k == 0) { Da_00dea7b8* d0 = m_12; const u8 p = m_28; return new CI_00dea7b8(a, b, d0, p); } Da_00dea7b8* d = fn_00df0a98(m_12); if (d == 0) { d = m_12; d->ar(); } const u8 p = m_28; CI_00dea7b8* c = new CI_00dea7b8(a, b, d, p); d->rr(); return c; }
// as ._ZNK11CI_00dea7b82clEP11En_00dea7b8S1_i 00dea7b8
