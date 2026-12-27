// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e0bc4c { char m_bool; hkBool_00e0bc4c() {} hkBool_00e0bc4c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e0bc4c { int m_finishing; };
struct hkThreadMemory_00e0bc4c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e0bc4c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e0bc4c {  virtual ~hkBaseObject_00e0bc4c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e0bc4c : hkBaseObject_00e0bc4c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e0bc4c() { m_referenceCount = 1; } 
    hkReferencedObject_00e0bc4c(hkFinishLoadedObjectFlag_00e0bc4c) {}
    virtual ~hkReferencedObject_00e0bc4c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e0bc4c* b = static_cast<hkReferencedObject_00e0bc4c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e0bc4c* b = static_cast<hkReferencedObject_00e0bc4c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e0bc4c> struct hkArray_00e0bc4c { T_00e0bc4c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e0bc4c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e0bc4c(hkFinishLoadedObjectFlag_00e0bc4c) {}
  ~hkArray_00e0bc4c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e0bc4c), 24); }
  T_00e0bc4c& operator[](int i) { return m_data[i]; } const T_00e0bc4c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e0bc4c* begin() { return m_data; }
  void pushBack(const T_00e0bc4c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e0bc4c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CF_00e0bc4c : hkReferencedObject_00e0bc4c { virtual ~CF_00e0bc4c() {} virtual void c0(); }; struct CM_00e0bc4c : hkReferencedObject_00e0bc4c { virtual ~CM_00e0bc4c() {} virtual void m0(); }; struct NM_00e0bc4c : CM_00e0bc4c {  }; struct NF_00e0bc4c : CF_00e0bc4c { NM_00e0bc4c m_8; virtual ~NF_00e0bc4c(); virtual void n0(); };
NF_00e0bc4c::~NF_00e0bc4c() {}
// as ._ZN11NF_00e0bc4cD1Ev 00e0bc4c
