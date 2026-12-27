// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e5da78 { char m_bool; hkBool_00e5da78() {} hkBool_00e5da78(bool b) { m_bool = b; }  operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e5da78 { int m_finishing; };
struct hkThreadMemory_00e5da78 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e5da78* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e5da78 {  virtual ~hkBaseObject_00e5da78() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e5da78 : hkBaseObject_00e5da78 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e5da78() { m_referenceCount = 1; } 
    hkReferencedObject_00e5da78(hkFinishLoadedObjectFlag_00e5da78) {}
    virtual ~hkReferencedObject_00e5da78() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e5da78* b = static_cast<hkReferencedObject_00e5da78*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e5da78* b = static_cast<hkReferencedObject_00e5da78*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e5da78> struct hkArray_00e5da78 { T_00e5da78* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e5da78() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e5da78(hkFinishLoadedObjectFlag_00e5da78) {}
  ~hkArray_00e5da78() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e5da78), 24); }
  T_00e5da78& operator[](int i) { return m_data[i]; } const T_00e5da78& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e5da78* begin() { return m_data; }
  void pushBack(const T_00e5da78& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e5da78)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CCD_00e5da78 : hkReferencedObject_00e5da78 {}; struct hkpConstraintInstance_00e5da78 : hkReferencedObject_00e5da78 { int m_8; CCD_00e5da78* m_data; int m_16; void* m_20; void* m_24; u32 z[7]; hkpConstraintInstance_00e5da78(int); virtual void a(); };
struct CCI_00e5da78; struct hkpAction_00e5da78 : hkReferencedObject_00e5da78 { void* m_8; void* m_12; u32 m_16; void* m_20; hkpAction_00e5da78(u32 u = 0) : m_8(0), m_12(0), m_16(u), m_20(0) {} virtual void ap(); }; struct Act_00e5da78 : hkpAction_00e5da78 { CCI_00e5da78* m_i; Act_00e5da78(CCI_00e5da78* i) : m_i(i) {} virtual void k(); void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e5da78* b = static_cast<hkReferencedObject_00e5da78*>(TM->allocateChunk(n, 42)); b->m_memSizeAndFlags = (u16)n; return b; } };
struct CCI_00e5da78 : hkpConstraintInstance_00e5da78 { hkArray_00e5da78<void*> m_a; Act_00e5da78* m_act; CCI_00e5da78(CCD_00e5da78* d); virtual void b(); };
CCI_00e5da78::CCI_00e5da78(CCD_00e5da78* d) : hkpConstraintInstance_00e5da78(1) { m_data = d; d->addReference(); m_20 = 0; m_24 = 0; m_act = new Act_00e5da78(this); }
// as ._ZN12CCI_00e5da78C1EP12CCD_00e5da78 00e5da78
// as ._ZN12CCI_00e5da78C2EP12CCD_00e5da78 00e5db54
