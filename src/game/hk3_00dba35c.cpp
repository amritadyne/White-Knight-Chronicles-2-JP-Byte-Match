// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dba35c { char m_bool; hkBool_00dba35c() {} hkBool_00dba35c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dba35c { int m_finishing; };
struct hkThreadMemory_00dba35c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dba35c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dba35c {  virtual ~hkBaseObject_00dba35c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dba35c : hkBaseObject_00dba35c {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dba35c() { m_referenceCount = 1; } hkReferencedObject_00dba35c(const hkReferencedObject_00dba35c&) { m_referenceCount = 1; }
    hkReferencedObject_00dba35c(hkFinishLoadedObjectFlag_00dba35c) {}
    virtual ~hkReferencedObject_00dba35c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dba35c* b = static_cast<hkReferencedObject_00dba35c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dba35c* b = static_cast<hkReferencedObject_00dba35c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dba35c> struct hkArray_00dba35c { T_00dba35c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dba35c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dba35c(hkFinishLoadedObjectFlag_00dba35c) {}
  ~hkArray_00dba35c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dba35c), 24); }
  T_00dba35c& operator[](int i) { return m_data[i]; } const T_00dba35c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dba35c* begin() { return m_data; }
  void pushBack(const T_00dba35c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dba35c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mg_00dba35c; struct C0_00dba35c : hkReferencedObject_00dba35c { Mg_00dba35c* m_8; C0_00dba35c(Mg_00dba35c* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dba35c* b = static_cast<hkReferencedObject_00dba35c*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1_00dba35c : C0_00dba35c { C1_00dba35c(Mg_00dba35c* m) : C0_00dba35c(m) {} virtual void a1(); }; struct C2_00dba35c : C1_00dba35c { C2_00dba35c(Mg_00dba35c* m) : C1_00dba35c(m) {} virtual void a2(); }; struct C3_00dba35c : C2_00dba35c { C3_00dba35c(Mg_00dba35c* m) : C2_00dba35c(m) {} virtual void a3(); }; struct Cd_00dba35c { const char* m_0; };struct Id_00dba35c { u16 v; Id_00dba35c() : v(0xffff) {} }; extern "C" void fn_00ede078(const void* v, void* o); struct ST_00dba35c : C1_00dba35c { u16 m_12; u32 m_16[4]; ST_00dba35c(const Cd_00dba35c& a, const Cd_00dba35c& b, Mg_00dba35c* m) : C1_00dba35c(m) { m_12 = 0xffff; fn_00ede078(b.m_0 + 32, m_16); } virtual void s0(); }; struct SU_00dba35c : ST_00dba35c { SU_00dba35c(const Cd_00dba35c& a, const Cd_00dba35c& b, Mg_00dba35c* m) : ST_00dba35c(a, b, m) {} virtual void s0(); };
void* f_00dba35c(const Cd_00dba35c& a, const Cd_00dba35c& b, const void*, Mg_00dba35c* m) { return new ST_00dba35c(a, b, m); }
// as ._Z10f_00dba35cRK11Cd_00dba35cS1_PKvP11Mg_00dba35c 00dba35c
