// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d15508 { char m_bool; hkBool_00d15508() {} hkBool_00d15508(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d15508 { int m_finishing; };
struct hkThreadMemory_00d15508 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d15508* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d15508 {  virtual ~hkBaseObject_00d15508() {} virtual void __first_virtual(); };
struct hkReferencedObject_L0_00d15508 : hkBaseObject_00d15508 { virtual ~hkReferencedObject_L0_00d15508() {} }; struct hkReferencedObject_00d15508 : hkReferencedObject_L0_00d15508 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d15508() { m_referenceCount = 1; } 
    hkReferencedObject_00d15508(hkFinishLoadedObjectFlag_00d15508) {}
    virtual ~hkReferencedObject_00d15508() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d15508* b = static_cast<hkReferencedObject_00d15508*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d15508* b = static_cast<hkReferencedObject_00d15508*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d15508> struct hkArray_00d15508 { T_00d15508* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d15508() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d15508(hkFinishLoadedObjectFlag_00d15508) {}
  ~hkArray_00d15508() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d15508), 24); }
  T_00d15508& operator[](int i) { return m_data[i]; } const T_00d15508& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d15508* begin() { return m_data; }
  void pushBack(const T_00d15508& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d15508)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ro_00d15508 : hkReferencedObject_00d15508 { void rr() __asm__("fn_00c922e8"); void ar() __asm__("fn_00c91ca4"); }; struct Tx_00d15508 { void fr(void* p) __asm__("fn_00c90708"); }; struct T12_00d15508 { void* m_0; void* m_4; hkBool_00d15508 m_8, m_9; }; struct RH_00d15508 : hkReferencedObject_00d15508 { virtual ~RH_00d15508() {} }; struct MH_00d15508 : RH_00d15508 { Ro_00d15508* m_8; void* m_12; hkBool_00d15508 m_16, m_17; void* m_20; hkArray_00d15508<T12_00d15508> m_24;  void operator delete(void* p) { hkReferencedObject_00d15508* b = static_cast<hkReferencedObject_00d15508*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 5); }  virtual ~MH_00d15508(); void cl() { hkArray_00d15508<T12_00d15508>& a = m_24; for (int i = 0; i < a.getSize(); i++) { T12_00d15508& t = a[i]; if (t.m_8) ((Tx_00d15508*)TM)->fr(t.m_4); if (t.m_9) ((Tx_00d15508*)TM)->fr(t.m_0); } a.m_size = 0; } };
MH_00d15508::~MH_00d15508() { cl(); if (m_20 && m_17) ((Tx_00d15508*)TM)->fr(m_20); if (m_16 && m_8) m_8->rr(); }
// as ._ZN11MH_00d15508D0Ev 00d15508
