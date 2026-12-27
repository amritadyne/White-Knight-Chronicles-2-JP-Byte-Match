// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x_00f5bb38) __builtin_expect(!!(x_00f5bb38), 1)
#define unlikely(x_00f5bb38) __builtin_expect(!!(x_00f5bb38), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f5bb38 { char m_bool; hkBool_00f5bb38() {} hkBool_00f5bb38(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f5bb38 { int m_finishing; };
struct hkThreadMemory_00f5bb38 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f5bb38* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f5bb38 { hkBaseObject_00f5bb38() {} virtual ~hkBaseObject_00f5bb38() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f5bb38 : hkBaseObject_00f5bb38 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f5bb38() : m_referenceCount(1) {} hkReferencedObject_00f5bb38(const hkReferencedObject_00f5bb38&) { m_referenceCount = 1; }
    hkReferencedObject_00f5bb38(hkFinishLoadedObjectFlag_00f5bb38) {}
    virtual ~hkReferencedObject_00f5bb38() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f5bb38* b = static_cast<hkReferencedObject_00f5bb38*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f5bb38* b = static_cast<hkReferencedObject_00f5bb38*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f5bb38> struct hkArray_00f5bb38 { T_00f5bb38* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f5bb38() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f5bb38(hkFinishLoadedObjectFlag_00f5bb38) {}
  ~hkArray_00f5bb38() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f5bb38), 24); }
  T_00f5bb38& operator[](int i) { return m_data[i]; } const T_00f5bb38& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f5bb38* begin() { return m_data; }
  void pushBack(const T_00f5bb38& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f5bb38)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct EV_00f5bb38 { u16 m_0; float m_4; u32 m_8; }; struct x_00f5bb38; struct A2_00f5bb38 { float t; u32 n; }; struct Tr_00f5bb38 { u32 z; A2_00f5bb38* d; int n; }; struct AN_00f5bb38 { u32 z[3]; float m_12; u32 y[3]; Tr_00f5bb38** m_28; int m_32; u32 g(float t, float dt, EV_00f5bb38* o, int n) const; };
u32 AN_00f5bb38::g(float t, float dt, EV_00f5bb38* o, int n) const { u32 c = 0; if (n) { const float e = t + dt; float w = -3.40282e+38f; if (e > m_12) w = e - m_12; for (u16 i = 0; i < m_32; i++) { const Tr_00f5bb38& r = *m_28[i]; for (int j = 0; j < r.n; j++) { const A2_00f5bb38& k = r.d[j]; const float f = k.t; if ((f >= t && e > f) || w > f) { o[c].m_0 = i; const A2_00f5bb38& q = r.d[j]; o[c].m_4 = q.t; o[c].m_8 = q.n; if (++c == n) return c; } } } }  return c; }
// as ._ZNK11AN_00f5bb381gEffP11EV_00f5bb38i 00f5bb38
