// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d74d30 { char m_bool; hkBool_00d74d30() {} hkBool_00d74d30(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d74d30 { int m_finishing; };
struct hkThreadMemory_00d74d30 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d74d30* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d74d30 {  virtual ~hkBaseObject_00d74d30() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d74d30 : hkBaseObject_00d74d30 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d74d30() { m_referenceCount = 1; } 
    hkReferencedObject_00d74d30(hkFinishLoadedObjectFlag_00d74d30) {}
    virtual ~hkReferencedObject_00d74d30() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d74d30* b = static_cast<hkReferencedObject_00d74d30*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d74d30* b = static_cast<hkReferencedObject_00d74d30*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d74d30> struct hkArray_00d74d30 { T_00d74d30* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d74d30() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d74d30(hkFinishLoadedObjectFlag_00d74d30) {}
  ~hkArray_00d74d30() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d74d30), 24); }
  T_00d74d30& operator[](int i) { return m_data[i]; } const T_00d74d30& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d74d30* begin() { return m_data; }
  void pushBack(const T_00d74d30& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d74d30)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sc_00d74d30 { u32 m_0, m_4; u32 z[6]; }; struct SC_00d74d30 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void rf(const char* n, u32 p, int k); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T_00d74d30> static inline void sa(SC_00d74d30* c, const char* nm, const hkArray_00d74d30<T_00d74d30>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d74d30)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00d74d30), s); } } struct Mm_00d74d30 { u32 z[2]; hkArray_00d74d30<Sc_00d74d30> m_8; hkArray_00d74d30<u16> m_20; hkArray_00d74d30<u32> m_32; void c(SC_00d74d30* c, const void* k) const; };
void Mm_00d74d30::c(SC_00d74d30* c, const void* k) const { sa(c, "indices16", m_20); sa(c, "indices32", m_32); const hkArray_00d74d30<Sc_00d74d30>& a = m_8; sa(c, "sections", a); const int n = a.m_size; for (int i = 0; i < n; i++) { const Sc_00d74d30& s = a[i]; c->rf("vertexBuffer", s.m_0, 0); c->rf("material", s.m_4, 0); } }
// as ._ZNK11Mm_00d74d301cEP11SC_00d74d30PKv 00d74d30
