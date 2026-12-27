// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dae888 { char m_bool; hkBool_00dae888() {} hkBool_00dae888(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dae888 { int m_finishing; };
struct hkThreadMemory_00dae888 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dae888* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dae888 { hkBaseObject_00dae888() {} virtual ~hkBaseObject_00dae888() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dae888 : hkBaseObject_00dae888 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dae888() { m_referenceCount = 1; } hkReferencedObject_00dae888(const hkReferencedObject_00dae888&) { m_referenceCount = 1; }
    hkReferencedObject_00dae888(hkFinishLoadedObjectFlag_00dae888) {}
    virtual ~hkReferencedObject_00dae888() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dae888* b = static_cast<hkReferencedObject_00dae888*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dae888* b = static_cast<hkReferencedObject_00dae888*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dae888> struct hkArray_00dae888 { T_00dae888* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dae888() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dae888(hkFinishLoadedObjectFlag_00dae888) {}
  ~hkArray_00dae888() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dae888), 24); }
  T_00dae888& operator[](int i) { return m_data[i]; } const T_00dae888& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dae888* begin() { return m_data; }
  void pushBack(const T_00dae888& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dae888)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct T12_00dae888 { u32 a, b, c; }; struct C1_00dae888 : hkReferencedObject_00dae888 { u32 m_8;  }; struct C2_00dae888 : C1_00dae888 { hkArray_00dae888<T12_00dae888> m_12; virtual ~C2_00dae888() {}  }; struct C3_00dae888 : C2_00dae888 { virtual ~C3_00dae888() {}  }; struct C4_L0_00dae888 : C3_00dae888 { virtual ~C4_L0_00dae888() {} C4_L0_00dae888() : C3_00dae888() {} template <class A0_00dae888> C4_L0_00dae888(const A0_00dae888& a0) : C3_00dae888(a0) {} template <class A0_00dae888, class A1_00dae888> C4_L0_00dae888(const A0_00dae888& a0, const A1_00dae888& a1) : C3_00dae888(a0, a1) {} template <class A0_00dae888, class A1_00dae888, class A2_00dae888> C4_L0_00dae888(const A0_00dae888& a0, const A1_00dae888& a1, const A2_00dae888& a2) : C3_00dae888(a0, a1, a2) {} template <class A0_00dae888, class A1_00dae888, class A2_00dae888, class A3_00dae888> C4_L0_00dae888(const A0_00dae888& a0, const A1_00dae888& a1, const A2_00dae888& a2, const A3_00dae888& a3) : C3_00dae888(a0, a1, a2, a3) {} template <class A0_00dae888, class A1_00dae888, class A2_00dae888, class A3_00dae888, class A4_00dae888> C4_L0_00dae888(const A0_00dae888& a0, const A1_00dae888& a1, const A2_00dae888& a2, const A3_00dae888& a3, const A4_00dae888& a4) : C3_00dae888(a0, a1, a2, a3, a4) {} template <class A0_00dae888, class A1_00dae888, class A2_00dae888, class A3_00dae888, class A4_00dae888, class A5_00dae888> C4_L0_00dae888(const A0_00dae888& a0, const A1_00dae888& a1, const A2_00dae888& a2, const A3_00dae888& a3, const A4_00dae888& a4, const A5_00dae888& a5) : C3_00dae888(a0, a1, a2, a3, a4, a5) {} }; struct C4_00dae888 : C4_L0_00dae888 { virtual ~C4_00dae888();  void operator delete(void* p) { TM->deallocateChunk(p, ((hkReferencedObject_00dae888*)p)->m_memSizeAndFlags, 32); } };
C4_00dae888::~C4_00dae888() { }
// as ._ZN11C4_00dae888D0Ev 00dae888
