// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdd428 { char m_bool; hkBool_00cdd428() {} hkBool_00cdd428(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdd428 { int m_finishing; };
struct hkThreadMemory_00cdd428 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdd428* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdd428 {  virtual ~hkBaseObject_00cdd428() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdd428 : hkBaseObject_00cdd428 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cdd428() { m_referenceCount = 1; } 
    hkReferencedObject_00cdd428(hkFinishLoadedObjectFlag_00cdd428) {}
    virtual ~hkReferencedObject_00cdd428() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdd428* b = static_cast<hkReferencedObject_00cdd428*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdd428* b = static_cast<hkReferencedObject_00cdd428*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdd428> struct hkArray_00cdd428 { T_00cdd428* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdd428() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdd428(hkFinishLoadedObjectFlag_00cdd428) {}
  ~hkArray_00cdd428() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdd428), 24); }
  T_00cdd428& operator[](int i) { return m_data[i]; } const T_00cdd428& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdd428* begin() { return m_data; }
  void pushBack(const T_00cdd428& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdd428)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mp_00cdd428 { u32 a[3]; void d() __asm__("fn_00cb8e40"); ~Mp_00cdd428() { d(); } }; struct Pr_00cdd428 { u32 a, b; }; struct Tr_00cdd428 : hkReferencedObject_00cdd428 { virtual ~Tr_00cdd428() {} virtual void t0(); }; struct Bt_00cdd428 { hkArray_00cdd428<Pr_00cdd428> a; Mp_00cdd428 b;  }; struct OT_00cdd428 : Tr_00cdd428 { u32 z[3]; Bt_00cdd428 m_20; virtual ~OT_00cdd428(); virtual void o0(); };
OT_00cdd428::~OT_00cdd428() {}
// as ._ZN11OT_00cdd428D1Ev 00cdd428
