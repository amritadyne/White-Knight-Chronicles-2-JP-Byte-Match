// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e65a48 { char m_bool; hkBool_00e65a48() {} hkBool_00e65a48(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e65a48 { int m_finishing; };
struct hkThreadMemory_00e65a48 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e65a48* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e65a48 {  virtual ~hkBaseObject_00e65a48() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e65a48 : hkBaseObject_00e65a48 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e65a48() { m_referenceCount = 1; } 
    hkReferencedObject_00e65a48(hkFinishLoadedObjectFlag_00e65a48) {}
    virtual ~hkReferencedObject_00e65a48() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e65a48* b = static_cast<hkReferencedObject_00e65a48*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e65a48* b = static_cast<hkReferencedObject_00e65a48*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e65a48> struct hkArray_00e65a48 { T_00e65a48* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e65a48() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e65a48(hkFinishLoadedObjectFlag_00e65a48) {}
  ~hkArray_00e65a48() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e65a48), 24); }
  T_00e65a48& operator[](int i) { return m_data[i]; } const T_00e65a48& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e65a48* begin() { return m_data; }
  void pushBack(const T_00e65a48& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e65a48)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct RO_00e65a48 : hkBaseObject_00e65a48 { u16 m_4, m_6; RO_00e65a48() { m_6 = 1; } RO_00e65a48(const RO_00e65a48& o) { m_6 = 1; } void* operator new(__SIZE_TYPE__ n) { RO_00e65a48* p = (RO_00e65a48*)TM->allocateChunk(n, 44); p->m_4 = n; return p; } }; struct CM_00e65a48 : RO_00e65a48 { u8 m_8; CM_00e65a48() {} CM_00e65a48(const CM_00e65a48& o) : RO_00e65a48(o), m_8(o.m_8) {} virtual CM_00e65a48* c() const; }; struct LM_00e65a48 : CM_00e65a48 { float m_12, m_16; LM_00e65a48() {} LM_00e65a48(const LM_00e65a48& o) : CM_00e65a48(o), m_12(o.m_12), m_16(o.m_16) {} virtual CM_00e65a48* c() const; }; struct PM_00e65a48 : LM_00e65a48 { u32 m_20, m_24, m_28, m_32, m_36; PM_00e65a48() {}  virtual CM_00e65a48* c() const; };
CM_00e65a48* PM_00e65a48::c() const { return new PM_00e65a48(*this); }
// as ._ZNK11PM_00e65a481cEv 00e65a48
