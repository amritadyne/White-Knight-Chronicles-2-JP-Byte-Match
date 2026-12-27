// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dbd8a0 { char m_bool; hkBool_00dbd8a0() {} hkBool_00dbd8a0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dbd8a0 { int m_finishing; };
struct hkThreadMemory_00dbd8a0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dbd8a0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dbd8a0 { hkBaseObject_00dbd8a0() { }  hkBaseObject_00dbd8a0(int) {} virtual ~hkBaseObject_00dbd8a0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dbd8a0 : hkBaseObject_00dbd8a0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dbd8a0() { m_referenceCount = 1; } hkReferencedObject_00dbd8a0(const hkReferencedObject_00dbd8a0&) { m_referenceCount = 1; }
    hkReferencedObject_00dbd8a0(hkFinishLoadedObjectFlag_00dbd8a0) {}
    virtual ~hkReferencedObject_00dbd8a0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbd8a0* b = static_cast<hkReferencedObject_00dbd8a0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dbd8a0* b = static_cast<hkReferencedObject_00dbd8a0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dbd8a0> struct hkArray_00dbd8a0 { T_00dbd8a0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dbd8a0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dbd8a0(hkFinishLoadedObjectFlag_00dbd8a0) {}
  ~hkArray_00dbd8a0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dbd8a0), 24); }
  T_00dbd8a0& operator[](int i) { return m_data[i]; } const T_00dbd8a0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dbd8a0* begin() { return m_data; }
  void pushBack(const T_00dbd8a0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dbd8a0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CA_00dbd8a0 : hkBaseObject_00dbd8a0 { u16 m_4, m_6; void operator delete(void* p) { TM->deallocateChunk(p, static_cast<CA_00dbd8a0*>(p)->m_4, 32); } virtual ~CA_00dbd8a0() {} }; struct X0_00dbd8a0 : CA_00dbd8a0 { virtual ~X0_00dbd8a0() {} virtual void x0(); }; struct X2_00dbd8a0 : X0_00dbd8a0 { virtual ~X2_00dbd8a0() {} virtual void x2(); }; struct X3_00dbd8a0 : X2_00dbd8a0 { virtual ~X3_00dbd8a0() {} virtual void x3(); }; struct X1_00dbd8a0 : X3_00dbd8a0 { virtual ~X1_00dbd8a0() {} }; struct GA_00dbd8a0 : X1_00dbd8a0 { virtual ~GA_00dbd8a0() {} virtual void g0(); }; struct W1_00dbd8a0 : GA_00dbd8a0 { virtual ~W1_00dbd8a0() {} virtual void w1(); }; struct W2_00dbd8a0 : W1_00dbd8a0 { virtual ~W2_00dbd8a0() {} virtual void w2(); }; struct W3_00dbd8a0 : W2_00dbd8a0 { virtual ~W3_00dbd8a0() {} virtual void w3(); }; struct PG_00dbd8a0 : W2_00dbd8a0 { virtual ~PG_00dbd8a0(); virtual void p0(); };
PG_00dbd8a0::~PG_00dbd8a0() {}
// as ._ZN11PG_00dbd8a0D0Ev 00dbd8a0
