// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c93df0 { char m_bool; hkBool_00c93df0() {} hkBool_00c93df0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c93df0 { int m_finishing; };
struct hkThreadMemory_00c93df0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c93df0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c93df0 {  virtual ~hkBaseObject_00c93df0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c93df0 : hkBaseObject_00c93df0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c93df0() { m_referenceCount = 1; } 
    hkReferencedObject_00c93df0(hkFinishLoadedObjectFlag_00c93df0) {}
    virtual ~hkReferencedObject_00c93df0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c93df0* b = static_cast<hkReferencedObject_00c93df0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c93df0* b = static_cast<hkReferencedObject_00c93df0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c93df0> struct hkArray_00c93df0 { T_00c93df0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c93df0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c93df0(hkFinishLoadedObjectFlag_00c93df0) {}
  ~hkArray_00c93df0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c93df0), 24); }
  T_00c93df0& operator[](int i) { return m_data[i]; } const T_00c93df0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c93df0* begin() { return m_data; }
  void pushBack(const T_00c93df0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c93df0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00c93df0 { u32 z; const Cl_00c93df0* m_4; u32 y[5]; int m_28; const int* m_32; int nm() const { int n = m_28; for (const Cl_00c93df0* p = m_4; p; p = p->m_4) n += p->m_28; return n; } };
int f_00c93df0(const Cl_00c93df0* c, int i) { int k = i - c->nm(); do { k += c->m_28; if (k >= 0) { if (c->m_32) return c->m_32[k] >= 0; return 0; } c = c->m_4; } while (c); return 0; }
// as ._Z10f_00c93df0PK11Cl_00c93df0i 00c93df0
