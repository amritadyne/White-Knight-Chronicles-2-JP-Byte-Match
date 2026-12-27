// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e65c1c { char m_bool; hkBool_00e65c1c() {} hkBool_00e65c1c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e65c1c { int m_finishing; };
struct hkThreadMemory_00e65c1c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e65c1c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e65c1c {  virtual ~hkBaseObject_00e65c1c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e65c1c : hkBaseObject_00e65c1c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e65c1c() { m_referenceCount = 1; } 
    hkReferencedObject_00e65c1c(hkFinishLoadedObjectFlag_00e65c1c) {}
    virtual ~hkReferencedObject_00e65c1c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e65c1c* b = static_cast<hkReferencedObject_00e65c1c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e65c1c* b = static_cast<hkReferencedObject_00e65c1c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e65c1c> struct hkArray_00e65c1c { T_00e65c1c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e65c1c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e65c1c(hkFinishLoadedObjectFlag_00e65c1c) {}
  ~hkArray_00e65c1c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e65c1c), 24); }
  T_00e65c1c& operator[](int i) { return m_data[i]; } const T_00e65c1c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e65c1c* begin() { return m_data; }
  void pushBack(const T_00e65c1c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e65c1c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct RO_00e65c1c : hkBaseObject_00e65c1c { u16 m_4, m_6; RO_00e65c1c() { m_6 = 1; } RO_00e65c1c(const RO_00e65c1c& o) { m_6 = 1; } void* operator new(__SIZE_TYPE__ n) { RO_00e65c1c* p = (RO_00e65c1c*)TM->allocateChunk(n, 44); p->m_4 = n; return p; } }; struct CM_00e65c1c : RO_00e65c1c { u8 m_8; CM_00e65c1c() {} CM_00e65c1c(const CM_00e65c1c& o) : RO_00e65c1c(o), m_8(o.m_8) {} virtual CM_00e65c1c* c() const; }; struct LM_00e65c1c : CM_00e65c1c { float m_12, m_16; LM_00e65c1c() {} LM_00e65c1c(const LM_00e65c1c& o) : CM_00e65c1c(o), m_12(o.m_12), m_16(o.m_16) {} virtual CM_00e65c1c* c() const; }; struct PM_00e65c1c : LM_00e65c1c { float m_20, m_24, m_28, m_32; PM_00e65c1c() {}  virtual CM_00e65c1c* c() const; };
CM_00e65c1c* PM_00e65c1c::c() const { return new PM_00e65c1c(*this); }
// as ._ZNK11PM_00e65c1c1cEv 00e65c1c
