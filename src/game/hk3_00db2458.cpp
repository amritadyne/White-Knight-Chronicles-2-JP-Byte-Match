// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db2458 { char m_bool; hkBool_00db2458() {} hkBool_00db2458(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db2458 { int m_finishing; };
struct hkThreadMemory_00db2458 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db2458* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db2458 {  virtual ~hkBaseObject_00db2458() {} virtual void __first_virtual(); };
struct hkReferencedObject_00db2458 : hkBaseObject_00db2458 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00db2458() { m_referenceCount = 1; } 
    hkReferencedObject_00db2458(hkFinishLoadedObjectFlag_00db2458) {}
    virtual ~hkReferencedObject_00db2458() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db2458* b = static_cast<hkReferencedObject_00db2458*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db2458* b = static_cast<hkReferencedObject_00db2458*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db2458> struct hkArray_00db2458 { T_00db2458* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db2458() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db2458(hkFinishLoadedObjectFlag_00db2458) {}
  ~hkArray_00db2458() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db2458), 24); }
  T_00db2458& operator[](int i) { return m_data[i]; } const T_00db2458& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db2458* begin() { return m_data; }
  void pushBack(const T_00db2458& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db2458)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mg_00db2458; struct C0_00db2458 : hkReferencedObject_00db2458 { Mg_00db2458* m_8; C0_00db2458(Mg_00db2458* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db2458* b = static_cast<hkReferencedObject_00db2458*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct Cd_00db2458 { const char* m_0; };struct A3_00db2458 { void* d; int n; int c; A3_00db2458() : d(0), n(0), c(0x80000000) {} }; extern "C" void fn_00e7c0b8(A3_00db2458& a); struct LA_00db2458 : C0_00db2458 { const void* m_12; A3_00db2458 m_16; LA_00db2458(const Cd_00db2458& b, Mg_00db2458* m) : C0_00db2458(m) { m_12 = b.m_0; fn_00e7c0b8(m_16); } virtual void s0(); }; struct LB_00db2458 : LA_00db2458 { LB_00db2458(const Cd_00db2458& b, Mg_00db2458* m) : LA_00db2458(b, m) {} virtual void s0(); }; struct LC_00db2458 : LB_00db2458 { LC_00db2458(const Cd_00db2458& b, Mg_00db2458* m) : LB_00db2458(b, m) {} virtual void s0(); }; struct LD_00db2458 : LC_00db2458 { LD_00db2458(const Cd_00db2458& b, Mg_00db2458* m) : LC_00db2458(b, m) {} virtual void s0(); };
void* f_00db2458(void*, const void*, const Cd_00db2458& b, Mg_00db2458* m) { return new LC_00db2458(b, m); }
// as ._Z10f_00db2458PvPKvRK11Cd_00db2458P11Mg_00db2458 00db2458
