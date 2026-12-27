// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct T12 { u32 a, b, c; }; struct C1 : hkReferencedObject { u32 m_8;  }; struct C2 : C1 { hkArray<T12> m_12; virtual ~C2() {}  }; struct C3 : C2 { virtual ~C3() {}  }; struct C4_L0 : C3 { virtual ~C4_L0() {} C4_L0() : C3() {} template <class A0> C4_L0(const A0& a0) : C3(a0) {} template <class A0, class A1> C4_L0(const A0& a0, const A1& a1) : C3(a0, a1) {} template <class A0, class A1, class A2> C4_L0(const A0& a0, const A1& a1, const A2& a2) : C3(a0, a1, a2) {} template <class A0, class A1, class A2, class A3> C4_L0(const A0& a0, const A1& a1, const A2& a2, const A3& a3) : C3(a0, a1, a2, a3) {} template <class A0, class A1, class A2, class A3, class A4> C4_L0(const A0& a0, const A1& a1, const A2& a2, const A3& a3, const A4& a4) : C3(a0, a1, a2, a3, a4) {} template <class A0, class A1, class A2, class A3, class A4, class A5> C4_L0(const A0& a0, const A1& a1, const A2& a2, const A3& a3, const A4& a4, const A5& a5) : C3(a0, a1, a2, a3, a4, a5) {} }; struct C4 : C4_L0 { virtual ~C4();  void operator delete(void* p) { TM->deallocateChunk(p, ((hkReferencedObject*)p)->m_memSizeAndFlags, 32); } };
C4::~C4() { }
// as ._ZN2C4D0Ev 00dae888