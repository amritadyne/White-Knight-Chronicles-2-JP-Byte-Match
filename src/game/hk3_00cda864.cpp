// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cda864 { char m_bool; hkBool_00cda864() {} hkBool_00cda864(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cda864 { int m_finishing; };
struct hkThreadMemory_00cda864 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cda864* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cda864 {  virtual ~hkBaseObject_00cda864() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cda864 : hkBaseObject_00cda864 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cda864() { m_referenceCount = 1; } 
    hkReferencedObject_00cda864(hkFinishLoadedObjectFlag_00cda864) {}
    virtual ~hkReferencedObject_00cda864() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cda864* b = static_cast<hkReferencedObject_00cda864*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cda864* b = static_cast<hkReferencedObject_00cda864*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cda864> struct hkArray_00cda864 { T_00cda864* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cda864() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cda864(hkFinishLoadedObjectFlag_00cda864) {}
  ~hkArray_00cda864() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cda864), 24); }
  T_00cda864& operator[](int i) { return m_data[i]; } const T_00cda864& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cda864* begin() { return m_data; }
  void pushBack(const T_00cda864& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cda864)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void fn_00c90708(void* t, void* p); struct Mp_00cda864 { u32 a[3]; void d() __asm__("fn_00cb8e40"); ~Mp_00cda864() { d(); } }; struct CF_00cda864 : hkBaseObject_00cda864 { u16 m_4, m_6; virtual ~CF_00cda864() {} void operator delete(void* p) { TM->deallocateChunk(p, static_cast<CF_00cda864*>(p)->m_4, 6); } }; struct PR_00cda864 : CF_00cda864 { Mp_00cda864 m_8; void* m_20; virtual ~PR_00cda864(); virtual void p0(); };
PR_00cda864::~PR_00cda864() { fn_00c90708(TM, m_20); }
// as ._ZN11PR_00cda864D0Ev 00cda864
