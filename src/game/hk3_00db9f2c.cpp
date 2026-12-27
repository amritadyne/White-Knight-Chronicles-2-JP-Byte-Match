// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db9f2c { char m_bool; hkBool_00db9f2c() {} hkBool_00db9f2c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db9f2c { int m_finishing; };
struct hkThreadMemory_00db9f2c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db9f2c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db9f2c { hkBaseObject_00db9f2c() { }  hkBaseObject_00db9f2c(int) {} virtual ~hkBaseObject_00db9f2c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00db9f2c : hkBaseObject_00db9f2c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00db9f2c() { m_referenceCount = 1; } 
    hkReferencedObject_00db9f2c(hkFinishLoadedObjectFlag_00db9f2c) {}
    virtual ~hkReferencedObject_00db9f2c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db9f2c* b = static_cast<hkReferencedObject_00db9f2c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db9f2c* b = static_cast<hkReferencedObject_00db9f2c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db9f2c> struct hkArray_00db9f2c { T_00db9f2c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db9f2c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db9f2c(hkFinishLoadedObjectFlag_00db9f2c) {}
  ~hkArray_00db9f2c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db9f2c), 24); }
  T_00db9f2c& operator[](int i) { return m_data[i]; } const T_00db9f2c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db9f2c* begin() { return m_data; }
  void pushBack(const T_00db9f2c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db9f2c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mg_00db9f2c; struct C0_00db9f2c : hkReferencedObject_00db9f2c { Mg_00db9f2c* m_8; C0_00db9f2c(Mg_00db9f2c* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db9f2c* b = static_cast<hkReferencedObject_00db9f2c*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1_00db9f2c : C0_00db9f2c { C1_00db9f2c(Mg_00db9f2c* m) : C0_00db9f2c(m) {} virtual void a1(); }; struct C2_00db9f2c : C1_00db9f2c { C2_00db9f2c(Mg_00db9f2c* m) : C1_00db9f2c(m) {} virtual void a2(); }; struct C3_00db9f2c : C2_00db9f2c { C3_00db9f2c(Mg_00db9f2c* m) : C2_00db9f2c(m) {} virtual void a3(); }; struct Cd_00db9f2c { const char* m_0; };struct Id_00db9f2c { u16 v; Id_00db9f2c() : v(0xffff) {} }; extern "C" void fn_00ede078(const void* v, void* o); struct ST_00db9f2c : C1_00db9f2c { Id_00db9f2c m_12; u32 m_16[4]; ST_00db9f2c(const Cd_00db9f2c& a, const Cd_00db9f2c& b, Mg_00db9f2c* m) : C1_00db9f2c(m) {  fn_00ede078(a.m_0 + 32, m_16); } virtual void s0(); }; struct SU_00db9f2c : ST_00db9f2c { SU_00db9f2c(const Cd_00db9f2c& a, const Cd_00db9f2c& b, Mg_00db9f2c* m) : ST_00db9f2c(a, b, m) {} virtual void s0(); };
void* f_00db9f2c(const Cd_00db9f2c& a, const Cd_00db9f2c& b, const void*, Mg_00db9f2c* m) { return new SU_00db9f2c(a, b, m); }
// as ._Z10f_00db9f2cRK11Cd_00db9f2cS1_PKvP11Mg_00db9f2c 00db9f2c
