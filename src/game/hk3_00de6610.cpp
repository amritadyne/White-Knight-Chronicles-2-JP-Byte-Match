// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de6610 { char m_bool; hkBool_00de6610() {} hkBool_00de6610(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de6610 { int m_finishing; };
struct hkThreadMemory_00de6610 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de6610* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de6610 {  virtual ~hkBaseObject_00de6610() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de6610 : hkBaseObject_00de6610 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de6610() { m_referenceCount = 1; } 
    hkReferencedObject_00de6610(hkFinishLoadedObjectFlag_00de6610) {}
    virtual ~hkReferencedObject_00de6610() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de6610* b = static_cast<hkReferencedObject_00de6610*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de6610* b = static_cast<hkReferencedObject_00de6610*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de6610> struct hkArray_00de6610 { T_00de6610* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de6610() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de6610(hkFinishLoadedObjectFlag_00de6610) {}
  ~hkArray_00de6610() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de6610), 24); }
  T_00de6610& operator[](int i) { return m_data[i]; } const T_00de6610& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de6610* begin() { return m_data; }
  void pushBack(const T_00de6610& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de6610)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ry_00de6610 { u32 a[8]; }; extern const u32 g_0157a4e4; struct SC_00de6610 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T_00de6610> static inline void sa(SC_00de6610* c, const char* nm, const hkArray_00de6610<T_00de6610>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de6610)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00de6610), s); } } struct Ph_00de6610 { u32 z[4]; void cc(SC_00de6610* c, const u32* k) const __asm__("fn_00c91590"); }; struct SP_00de6610 : Ph_00de6610 { hkArray_00de6610<Ry_00de6610> m_16; void c(SC_00de6610* c) const; };
void SP_00de6610::c(SC_00de6610* c) const { sa(c, "Rays", m_16); Ph_00de6610::cc(c, &g_0157a4e4); }
// as ._ZNK11SP_00de66101cEP11SC_00de6610 00de6610
