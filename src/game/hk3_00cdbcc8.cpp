// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdbcc8 { char m_bool; hkBool_00cdbcc8() {} hkBool_00cdbcc8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdbcc8 { int m_finishing; };
struct hkThreadMemory_00cdbcc8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdbcc8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdbcc8 {  virtual ~hkBaseObject_00cdbcc8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdbcc8 : hkBaseObject_00cdbcc8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cdbcc8() { m_referenceCount = 1; } 
    hkReferencedObject_00cdbcc8(hkFinishLoadedObjectFlag_00cdbcc8) {}
    virtual ~hkReferencedObject_00cdbcc8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdbcc8* b = static_cast<hkReferencedObject_00cdbcc8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdbcc8* b = static_cast<hkReferencedObject_00cdbcc8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdbcc8> struct hkArray_00cdbcc8 { T_00cdbcc8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdbcc8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdbcc8(hkFinishLoadedObjectFlag_00cdbcc8) {}
  ~hkArray_00cdbcc8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdbcc8), 24); }
  T_00cdbcc8& operator[](int i) { return m_data[i]; } const T_00cdbcc8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdbcc8* begin() { return m_data; }
  void pushBack(const T_00cdbcc8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdbcc8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct TM3_00cdbcc8 { u32 z[9]; int m_max; struct FL_00cdbcc8 { void* head; int cnt; void put(void* p) { void** q = (void**)p; cnt++; *q = head; head = q; } } m_free[40]; void full(int row, void* p, int c) __asm__("fn_00c8e590");
  void fr(int row, void* p, int c) { if (m_free[row].cnt < m_max) m_free[row].put(p); else full(row, p, c); } };
struct PR_00cdbcc8 : hkReferencedObject_00cdbcc8 { u32 z8[4]; void* m_24; u32 z9[2]; virtual ~PR_00cdbcc8() __asm__("fn_00cda800"); virtual void p0(); }; template <class X_00cdbcc8> struct RP_00cdbcc8 { X_00cdbcc8* m_p; ~RP_00cdbcc8() { if (m_p) m_p->removeReference(); m_p = 0; } };
template <class X_00cdbcc8> struct HA_00cdbcc8 : hkArray_00cdbcc8<X_00cdbcc8> { void operator delete(void* p) { ((TM3_00cdbcc8*)TM)->fr(1, p, 24); } };
struct X8_00cdbcc8 { int a, b; };
struct BP_00cdbcc8 : PR_00cdbcc8 { hkArray_00cdbcc8<int> m_36; u32 z[17]; HA_00cdbcc8<X8_00cdbcc8>* m_116; hkReferencedObject_00cdbcc8* m_120; RP_00cdbcc8<hkReferencedObject_00cdbcc8> m_124; virtual ~BP_00cdbcc8(); virtual void b0(); };
BP_00cdbcc8::~BP_00cdbcc8() { delete m_120; delete m_116; ((hkReferencedObject_00cdbcc8*)m_24)->removeReference(); }
// as ._ZN11BP_00cdbcc8D1Ev 00cdbcc8
// as ._ZN11BP_00cdbcc8D2Ev 00cdbe58
