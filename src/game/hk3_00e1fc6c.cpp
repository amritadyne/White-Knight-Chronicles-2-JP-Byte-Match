// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e1fc6c { char m_bool; hkBool_00e1fc6c() {} hkBool_00e1fc6c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e1fc6c { int m_finishing; };
struct hkThreadMemory_00e1fc6c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e1fc6c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e1fc6c {  virtual ~hkBaseObject_00e1fc6c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e1fc6c : hkBaseObject_00e1fc6c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e1fc6c() { m_referenceCount = 1; } 
    hkReferencedObject_00e1fc6c(hkFinishLoadedObjectFlag_00e1fc6c) {}
    virtual ~hkReferencedObject_00e1fc6c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e1fc6c* b = static_cast<hkReferencedObject_00e1fc6c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e1fc6c* b = static_cast<hkReferencedObject_00e1fc6c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e1fc6c> struct hkArray_00e1fc6c { T_00e1fc6c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e1fc6c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e1fc6c(hkFinishLoadedObjectFlag_00e1fc6c) {}
  ~hkArray_00e1fc6c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e1fc6c), 24); }
  T_00e1fc6c& operator[](int i) { return m_data[i]; } const T_00e1fc6c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e1fc6c* begin() { return m_data; }
  void pushBack(const T_00e1fc6c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e1fc6c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SC_00e1fc6c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void ob(const char* n, const void* p, int f); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); void ac(const char* n, const void* p, int u, int a) __asm__("._ZN11SC_00cd9fa01aEPKcPKvii"); }; extern "C" int fn_00cd9adc(int n); template <class T_00e1fc6c> static inline void sa(SC_00e1fc6c* c, const char* nm, const hkArray_00e1fc6c<T_00e1fc6c>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e1fc6c)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00e1fc6c), s); } } struct Wo_00e1fc6c : hkReferencedObject_00e1fc6c { u32 z[2]; void* m_16; u32 y[15]; u16 m_80, m_82; void* m_84; void* m_88; u32 x; hkArray_00e1fc6c<u64> m_96; u32 w[3]; hkArray_00e1fc6c<V4> m_120; void cs(SC_00e1fc6c* c) const; }; void Wo_00e1fc6c::cs(SC_00e1fc6c* c) const { c->ob("Shape", m_16, 0); sa(c, "CollAgtPtr", m_96); sa(c, "Properties", m_120); if (m_84) { c->ac("ChildShapeAabbs", m_84, m_82 * 32, 0); c->ac("ChildShapeAabbs", m_88, m_82 * 4, 0); } }
// as ._ZNK11Wo_00e1fc6c2csEP11SC_00e1fc6c 00e1fc6c
