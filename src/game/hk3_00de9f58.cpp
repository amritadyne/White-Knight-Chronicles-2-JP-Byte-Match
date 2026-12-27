// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de9f58 { char m_bool; hkBool_00de9f58() {} hkBool_00de9f58(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de9f58 { int m_finishing; };
struct hkThreadMemory_00de9f58 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de9f58* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de9f58 { hkBaseObject_00de9f58() {} virtual ~hkBaseObject_00de9f58() ; virtual void __first_virtual(); };
struct hkReferencedObject_00de9f58 : hkBaseObject_00de9f58 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de9f58() : m_referenceCount(1) {} 
    hkReferencedObject_00de9f58(hkFinishLoadedObjectFlag_00de9f58) {}
    virtual ~hkReferencedObject_00de9f58() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de9f58* b = static_cast<hkReferencedObject_00de9f58*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de9f58* b = static_cast<hkReferencedObject_00de9f58*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de9f58> struct hkArray_00de9f58 { T_00de9f58* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de9f58() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de9f58(hkFinishLoadedObjectFlag_00de9f58) {}
  ~hkArray_00de9f58() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de9f58), 24); }
  T_00de9f58& operator[](int i) { return m_data[i]; } const T_00de9f58& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de9f58* begin() { return m_data; }
  void pushBack(const T_00de9f58& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de9f58)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sy_00de9f58 { u32 z[9]; hkReferencedObject_00de9f58* m_36; }; struct En_00de9f58 { u32 z[2]; Sy_00de9f58* m_8; }; struct CI_00de9f58 { u32 z[5]; hkReferencedObject_00de9f58* m_20[2]; En_00de9f58* ot() const { return (En_00de9f58*)(*(const u32*)&m_20[0] ^ *(const u32*)&m_20[1]); } En_00de9f58* o2(int i) const { return (En_00de9f58*)((u32)m_20[i] ^ (u32)m_20[1 - i]); } void f(); };
void CI_00de9f58::f() { for (int i = 0; i < 2; i++) { if (!m_20[i]) { En_00de9f58* e = ot(); if (e && e->m_8) { m_20[i] = e->m_8->m_36; m_20[i]->addReference(); } } } }
// as ._ZN11CI_00de9f581fEv 00de9f58
