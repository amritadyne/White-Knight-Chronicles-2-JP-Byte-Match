// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdd06c { char m_bool; hkBool_00cdd06c() {} hkBool_00cdd06c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdd06c { int m_finishing; };
struct hkThreadMemory_00cdd06c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdd06c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdd06c {  virtual ~hkBaseObject_00cdd06c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdd06c : hkBaseObject_00cdd06c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cdd06c() { m_referenceCount = 1; } 
    hkReferencedObject_00cdd06c(hkFinishLoadedObjectFlag_00cdd06c) {}
    virtual ~hkReferencedObject_00cdd06c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdd06c* b = static_cast<hkReferencedObject_00cdd06c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdd06c* b = static_cast<hkReferencedObject_00cdd06c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdd06c> struct hkArray_00cdd06c { T_00cdd06c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdd06c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdd06c(hkFinishLoadedObjectFlag_00cdd06c) {}
  ~hkArray_00cdd06c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdd06c), 24); }
  T_00cdd06c& operator[](int i) { return m_data[i]; } const T_00cdd06c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdd06c* begin() { return m_data; }
  void pushBack(const T_00cdd06c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdd06c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mp_00cdd06c { u32 a[3]; void d() __asm__("fn_00cb8e40"); ~Mp_00cdd06c() { d(); } }; struct Pr_00cdd06c { u32 a, b; }; struct Tr_00cdd06c : hkReferencedObject_00cdd06c { virtual ~Tr_00cdd06c() {} virtual void t0(); void operator delete(void* p) { hkReferencedObject_00cdd06c* b = static_cast<hkReferencedObject_00cdd06c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 22); } }; struct Bt_00cdd06c { hkArray_00cdd06c<Pr_00cdd06c> a; Mp_00cdd06c b;  }; struct OT_00cdd06c : Tr_00cdd06c { u32 z[3]; Bt_00cdd06c m_20; virtual ~OT_00cdd06c(); virtual void o0(); };
OT_00cdd06c::~OT_00cdd06c() {}
// as ._ZN11OT_00cdd06cD0Ev 00cdd06c
