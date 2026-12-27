// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fd3c7c { char m_bool; hkBool_00fd3c7c() {} hkBool_00fd3c7c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fd3c7c { int m_finishing; };
struct hkThreadMemory_00fd3c7c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fd3c7c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fd3c7c {  virtual ~hkBaseObject_00fd3c7c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fd3c7c : hkBaseObject_00fd3c7c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fd3c7c() { m_referenceCount = 1; } 
    hkReferencedObject_00fd3c7c(hkFinishLoadedObjectFlag_00fd3c7c) {}
    virtual ~hkReferencedObject_00fd3c7c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fd3c7c* b = static_cast<hkReferencedObject_00fd3c7c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fd3c7c* b = static_cast<hkReferencedObject_00fd3c7c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fd3c7c> struct hkArray_00fd3c7c { T_00fd3c7c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fd3c7c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fd3c7c(hkFinishLoadedObjectFlag_00fd3c7c) {}
  ~hkArray_00fd3c7c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fd3c7c), 24); }
  T_00fd3c7c& operator[](int i) { return m_data[i]; } const T_00fd3c7c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fd3c7c* begin() { return m_data; }
  void pushBack(const T_00fd3c7c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fd3c7c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct B22_00fd3c7c : hkBaseObject_00fd3c7c { u16 m_mem, m_ref; B22_00fd3c7c() { m_ref = 1; } virtual ~B22_00fd3c7c() {} void* operator new(__SIZE_TYPE__ n) { B22_00fd3c7c* b = static_cast<B22_00fd3c7c*>(TM->allocateChunk(n, 22)); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->deallocateChunk(p, static_cast<B22_00fd3c7c*>(p)->m_mem, 22); } };
struct M2_00fd3c7c { u32 a[3]; void i() __asm__("fn_01057714"); M2_00fd3c7c() { i(); } }; struct VR_00fd3c7c : B22_00fd3c7c { M2_00fd3c7c m_8; VR_00fd3c7c() {} virtual void v0(); };
VR_00fd3c7c* f_00fd3c7c() { return new VR_00fd3c7c; }
// as ._Z10f_00fd3c7cv 00fd3c7c
