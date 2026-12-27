// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e029c0 { char m_bool; hkBool_00e029c0() {} hkBool_00e029c0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e029c0 { int m_finishing; };
struct hkThreadMemory_00e029c0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e029c0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e029c0 {  virtual ~hkBaseObject_00e029c0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e029c0 : hkBaseObject_00e029c0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e029c0() : m_referenceCount(1) {} hkReferencedObject_00e029c0(const hkReferencedObject_00e029c0&) { m_referenceCount = 1; }
    hkReferencedObject_00e029c0(hkFinishLoadedObjectFlag_00e029c0) {}
    virtual ~hkReferencedObject_00e029c0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e029c0* b = static_cast<hkReferencedObject_00e029c0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e029c0* b = static_cast<hkReferencedObject_00e029c0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e029c0> struct hkArray_00e029c0 { T_00e029c0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e029c0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e029c0(hkFinishLoadedObjectFlag_00e029c0) {}
  ~hkArray_00e029c0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e029c0), 24); }
  T_00e029c0& operator[](int i) { return m_data[i]; } const T_00e029c0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e029c0* begin() { return m_data; }
  void pushBack(const T_00e029c0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e029c0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Li_00e029c0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void dl(void* p); }; struct Rf_00e029c0 : hkReferencedObject_00e029c0 { void rr() __asm__("fn_00c922e8"); }; template <class T_00e029c0> struct Rp_00e029c0 { T_00e029c0* p; ~Rp_00e029c0() { if (p) p->rr(); } }; struct Wo_00e029c0 : hkReferencedObject_00e029c0 { u32 z[2]; Rf_00e029c0* m_16; u32 w[19]; hkArray_00e029c0<u64> m_96; u32 y[3]; hkArray_00e029c0<V4> m_120; Rp_00e029c0<Rf_00e029c0> m_132; virtual ~Wo_00e029c0() { if (m_16) m_16->rr(); } }; struct Ph_00e029c0 : Wo_00e029c0 { hkArray_00e029c0<u32> m_136; hkArray_00e029c0<Li_00e029c0*> m_148; virtual ~Ph_00e029c0(); }; Ph_00e029c0::~Ph_00e029c0() { hkArray_00e029c0<Li_00e029c0*>& a = m_148; for (int i = a.m_size - 1; i >= 0; i--) { Li_00e029c0* l = a[i]; if (l) l->dl(this); } }
// as ._ZN11Ph_00e029c0D1Ev 00e029c0
