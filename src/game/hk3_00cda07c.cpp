// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cda07c { char m_bool; hkBool_00cda07c() {} hkBool_00cda07c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cda07c { int m_finishing; };
struct hkThreadMemory_00cda07c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cda07c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cda07c {  virtual ~hkBaseObject_00cda07c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cda07c : hkBaseObject_00cda07c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cda07c() { m_referenceCount = 1; } 
    hkReferencedObject_00cda07c(hkFinishLoadedObjectFlag_00cda07c) {}
    virtual ~hkReferencedObject_00cda07c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cda07c* b = static_cast<hkReferencedObject_00cda07c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cda07c* b = static_cast<hkReferencedObject_00cda07c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cda07c> struct hkArray_00cda07c { T_00cda07c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cda07c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cda07c(hkFinishLoadedObjectFlag_00cda07c) {}
  ~hkArray_00cda07c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cda07c), 24); }
  T_00cda07c& operator[](int i) { return m_data[i]; } const T_00cda07c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cda07c* begin() { return m_data; }
  void pushBack(const T_00cda07c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cda07c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct B22_00cda07c : hkBaseObject_00cda07c { u16 m_mem, m_ref; B22_00cda07c() { m_ref = 1; } virtual ~B22_00cda07c() {} void* operator new(__SIZE_TYPE__ n) { B22_00cda07c* b = static_cast<B22_00cda07c*>(TM->allocateChunk(n, 22)); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->deallocateChunk(p, static_cast<B22_00cda07c*>(p)->m_mem, 22); } };
struct SC_00cda07c : B22_00cda07c { void* m_8; virtual ~SC_00cda07c(); virtual void s0(); };
SC_00cda07c::~SC_00cda07c() { m_8 = 0; }
// as ._ZN11SC_00cda07cD0Ev 00cda07c
// as ._ZN11SC_00cda07cD1Ev 00cd9ea8
// as ._ZN11SC_00cda07cD2Ev 00cda0d4
