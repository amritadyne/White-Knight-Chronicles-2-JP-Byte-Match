// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fcd6d8 { char m_bool; hkBool_00fcd6d8() {} hkBool_00fcd6d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fcd6d8 { int m_finishing; };
struct hkThreadMemory_00fcd6d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fcd6d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fcd6d8 {  virtual ~hkBaseObject_00fcd6d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fcd6d8 : hkBaseObject_00fcd6d8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fcd6d8() { m_referenceCount = 1; } 
    hkReferencedObject_00fcd6d8(hkFinishLoadedObjectFlag_00fcd6d8) {}
    virtual ~hkReferencedObject_00fcd6d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fcd6d8* b = static_cast<hkReferencedObject_00fcd6d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fcd6d8* b = static_cast<hkReferencedObject_00fcd6d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fcd6d8> struct hkArray_00fcd6d8 { T_00fcd6d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fcd6d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fcd6d8(hkFinishLoadedObjectFlag_00fcd6d8) {}
  ~hkArray_00fcd6d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fcd6d8), 24); }
  T_00fcd6d8& operator[](int i) { return m_data[i]; } const T_00fcd6d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fcd6d8* begin() { return m_data; }
  void pushBack(const T_00fcd6d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fcd6d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Dm_00fcd6d8; struct Mp_00fcd6d8 { int* m_e; int m_n; int m_h; Dm_00fcd6d8* it() const; Dm_00fcd6d8* nx(Dm_00fcd6d8* i) const; };
Dm_00fcd6d8* Mp_00fcd6d8::nx(Dm_00fcd6d8* p) const { int i = int(p) + 1; for (; i <= m_h; ++i) { if (m_e[i] != -1) break; } return (Dm_00fcd6d8*)i; }
// as ._ZNK11Mp_00fcd6d82nxEP11Dm_00fcd6d8 00fcd6d8
