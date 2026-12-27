// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dbce4c { char m_bool; hkBool_00dbce4c() {} hkBool_00dbce4c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dbce4c { int m_finishing; };
struct hkThreadMemory_00dbce4c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dbce4c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dbce4c { hkBaseObject_00dbce4c() { }  hkBaseObject_00dbce4c(int) {} virtual ~hkBaseObject_00dbce4c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dbce4c : hkBaseObject_00dbce4c {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dbce4c() : m_referenceCount(1) {} 
    hkReferencedObject_00dbce4c(hkFinishLoadedObjectFlag_00dbce4c) {}
    virtual ~hkReferencedObject_00dbce4c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbce4c* b = static_cast<hkReferencedObject_00dbce4c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dbce4c* b = static_cast<hkReferencedObject_00dbce4c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dbce4c> struct hkArray_00dbce4c { T_00dbce4c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dbce4c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dbce4c(hkFinishLoadedObjectFlag_00dbce4c) {}
  ~hkArray_00dbce4c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dbce4c), 24); }
  T_00dbce4c& operator[](int i) { return m_data[i]; } const T_00dbce4c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dbce4c* begin() { return m_data; }
  void pushBack(const T_00dbce4c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dbce4c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CA_00dbce4c : hkBaseObject_00dbce4c { u16 m_4, m_6; void operator delete(void* p) { TM->deallocateChunk(p, static_cast<CA_00dbce4c*>(p)->m_4, 32); } virtual ~CA_00dbce4c() {} }; struct X0_00dbce4c : CA_00dbce4c { virtual ~X0_00dbce4c() {} virtual void x0(); }; struct X2_00dbce4c : X0_00dbce4c { virtual ~X2_00dbce4c() {} virtual void x2(); }; struct X3_00dbce4c : X2_00dbce4c { virtual ~X3_00dbce4c() {} virtual void x3(); }; struct X1_00dbce4c : X3_00dbce4c { virtual ~X1_00dbce4c() {} }; struct GA_00dbce4c : X1_00dbce4c { virtual ~GA_00dbce4c() {} virtual void g0(); }; struct W1_00dbce4c : GA_00dbce4c { virtual ~W1_00dbce4c() {} virtual void w1(); }; struct W2_00dbce4c : W1_00dbce4c { virtual ~W2_00dbce4c() {} virtual void w2(); }; struct PG_00dbce4c : W1_00dbce4c { virtual ~PG_00dbce4c(); virtual void p0(); };
PG_00dbce4c::~PG_00dbce4c() {}
// as ._ZN11PG_00dbce4cD1Ev 00dbce4c
