// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fd3838 { char m_bool; hkBool_00fd3838() {} hkBool_00fd3838(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fd3838 { int m_finishing; };
struct hkThreadMemory_00fd3838 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fd3838* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fd3838 {  virtual ~hkBaseObject_00fd3838() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fd3838 : hkBaseObject_00fd3838 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fd3838() { m_referenceCount = 1; } 
    hkReferencedObject_00fd3838(hkFinishLoadedObjectFlag_00fd3838) {}
    virtual ~hkReferencedObject_00fd3838() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fd3838* b = static_cast<hkReferencedObject_00fd3838*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fd3838* b = static_cast<hkReferencedObject_00fd3838*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fd3838> struct hkArray_00fd3838 { T_00fd3838* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fd3838() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fd3838(hkFinishLoadedObjectFlag_00fd3838) {}
  ~hkArray_00fd3838() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fd3838), 24); }
  T_00fd3838& operator[](int i) { return m_data[i]; } const T_00fd3838& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fd3838* begin() { return m_data; }
  void pushBack(const T_00fd3838& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fd3838)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct B22_00fd3838 : hkBaseObject_00fd3838 { u16 m_mem, m_ref; B22_00fd3838() { m_ref = 1; } virtual ~B22_00fd3838() {} void* operator new(__SIZE_TYPE__ n) { B22_00fd3838* b = static_cast<B22_00fd3838*>(TM->allocateChunk(n, 22)); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->deallocateChunk(p, static_cast<B22_00fd3838*>(p)->m_mem, 22); } };
struct M2_00fd3838 { u32 a[4]; void i(void* o) __asm__("fn_00fcd98c"); M2_00fd3838(void* o) { i(o); } }; struct VR_00fd3838 : B22_00fd3838 { M2_00fd3838 m_8; VR_00fd3838() : m_8(this) {} virtual void v0(); };
VR_00fd3838* f_00fd3838() { return new VR_00fd3838; }
// as ._Z10f_00fd3838v 00fd3838
