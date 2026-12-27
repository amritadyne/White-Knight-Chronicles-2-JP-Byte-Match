// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db250c { char m_bool; hkBool_00db250c() {} hkBool_00db250c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db250c { int m_finishing; };
struct hkThreadMemory_00db250c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db250c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db250c {  virtual ~hkBaseObject_00db250c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00db250c : hkBaseObject_00db250c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00db250c() { m_referenceCount = 1; } 
    hkReferencedObject_00db250c(hkFinishLoadedObjectFlag_00db250c) {}
    virtual ~hkReferencedObject_00db250c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db250c* b = static_cast<hkReferencedObject_00db250c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db250c* b = static_cast<hkReferencedObject_00db250c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db250c> struct hkArray_00db250c { T_00db250c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db250c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db250c(hkFinishLoadedObjectFlag_00db250c) {}
  ~hkArray_00db250c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db250c), 24); }
  T_00db250c& operator[](int i) { return m_data[i]; } const T_00db250c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db250c* begin() { return m_data; }
  void pushBack(const T_00db250c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db250c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mg_00db250c; struct CA_00db250c : hkReferencedObject_00db250c { Mg_00db250c* m_8; CA_00db250c(Mg_00db250c* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db250c* b = static_cast<hkReferencedObject_00db250c*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct Cd_00db250c { const char* m_0; };struct A3_00db250c { void* d; int n; int c; A3_00db250c() : d(0), n(0), c(0x80000000) {} }; extern "C" void fn_00e7c0b8(A3_00db250c& a); struct LA_00db250c : CA_00db250c { const void* m_12; A3_00db250c m_16; LA_00db250c(const Cd_00db250c& b, Mg_00db250c* m) : CA_00db250c(m) { m_12 = b.m_0; fn_00e7c0b8(m_16); } virtual void s0(); };
void* f_00db250c(void*, const void*, const Cd_00db250c& b, Mg_00db250c* m) { return new LA_00db250c(b, m); }
// as ._Z10f_00db250cPvPKvRK11Cd_00db250cP11Mg_00db250c 00db250c
