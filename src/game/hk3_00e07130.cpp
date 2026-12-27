// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e07130 { char m_bool; hkBool_00e07130() {} hkBool_00e07130(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e07130 { int m_finishing; };
struct hkThreadMemory_00e07130 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e07130* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e07130 {  virtual ~hkBaseObject_00e07130() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e07130 : hkBaseObject_00e07130 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e07130() { m_referenceCount = 1; } 
    hkReferencedObject_00e07130(hkFinishLoadedObjectFlag_00e07130) {}
    virtual ~hkReferencedObject_00e07130() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e07130* b = static_cast<hkReferencedObject_00e07130*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e07130* b = static_cast<hkReferencedObject_00e07130*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e07130> struct hkArray_00e07130 { T_00e07130* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e07130() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e07130(hkFinishLoadedObjectFlag_00e07130) {}
  ~hkArray_00e07130() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e07130), 24); }
  T_00e07130& operator[](int i) { return m_data[i]; } const T_00e07130& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e07130* begin() { return m_data; }
  void pushBack(const T_00e07130& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e07130)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ar_00e07130 { u32 d; int n; int c; Ar_00e07130() : d(0), n(0), c(0x80000000) {} }; template<int N> struct Aq_00e07130 { u32 d; int n; int c; Aq_00e07130() : d(0), n(0), c(0x80000000) {} }; struct Mc_00e07130 { u32 m_0; u16 m_4; Mc_00e07130() : m_0(0xffffffd1), m_4(0) {} }; struct Wo_00e07130 : hkReferencedObject_00e07130 { u32 z[8]; Ar_00e07130 m_40, m_52, m_64; u32 y[22]; Mc_00e07130 m_164; u32 x[25]; Aq_00e07130<0> b0; Aq_00e07130<1> b1; Aq_00e07130<2> b2; Aq_00e07130<3> b3; Aq_00e07130<4> b4; Aq_00e07130<5> b5; Aq_00e07130<6> b6; Aq_00e07130<7> b7; Aq_00e07130<8> b8; Aq_00e07130<9> b9; Aq_00e07130<10> b10; Aq_00e07130<11> b11; Aq_00e07130<12> b12; Wo_00e07130(); virtual ~Wo_00e07130(); };
Wo_00e07130::Wo_00e07130() {  }
// as ._ZN11Wo_00e07130C1Ev 00e07130
