// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f9dba0 { char m_bool; hkBool_00f9dba0() {} hkBool_00f9dba0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f9dba0 { void* m_finishing; };
struct hkThreadMemory_00f9dba0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f9dba0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f9dba0 {  virtual ~hkBaseObject_00f9dba0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f9dba0 : hkBaseObject_00f9dba0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f9dba0() { m_referenceCount = 1; } 
    hkReferencedObject_00f9dba0(hkFinishLoadedObjectFlag_00f9dba0) {}
    virtual ~hkReferencedObject_00f9dba0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f9dba0* b = static_cast<hkReferencedObject_00f9dba0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f9dba0* b = static_cast<hkReferencedObject_00f9dba0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f9dba0> struct hkArray_00f9dba0 { T_00f9dba0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f9dba0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f9dba0(hkFinishLoadedObjectFlag_00f9dba0) {}
  ~hkArray_00f9dba0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f9dba0), 24); }
  T_00f9dba0& operator[](int i) { return m_data[i]; } const T_00f9dba0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f9dba0* begin() { return m_data; }
  void pushBack(const T_00f9dba0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f9dba0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Q4_00f9dba0 { float v[4]; Q4_00f9dba0() { v[0] = 0; v[1] = 0; v[3] = v[2] = 0; } }; 
Q4_00f9dba0 f_00f9dba0(const Q4_00f9dba0& a, const Q4_00f9dba0& b) { Q4_00f9dba0 r; r.v[0] = a.v[0] < b.v[0] ? a.v[0] : b.v[0]; r.v[1] = a.v[1] < b.v[1] ? a.v[1] : b.v[1]; r.v[2] = a.v[2] < b.v[2] ? a.v[2] : b.v[2]; r.v[3] = a.v[3] < b.v[3] ? a.v[3] : b.v[3]; return r; }
// as ._Z10f_00f9dba0RK11Q4_00f9dba0S1_ 00f9dba0
