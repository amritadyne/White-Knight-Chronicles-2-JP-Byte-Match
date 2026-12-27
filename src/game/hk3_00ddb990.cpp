// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ddb990 { char m_bool; hkBool_00ddb990() {} hkBool_00ddb990(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ddb990 { int m_finishing; };
struct hkThreadMemory_00ddb990 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ddb990* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ddb990 {  virtual ~hkBaseObject_00ddb990() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ddb990 : hkBaseObject_00ddb990 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ddb990() { m_referenceCount = 1; } 
    hkReferencedObject_00ddb990(hkFinishLoadedObjectFlag_00ddb990) {}
    virtual ~hkReferencedObject_00ddb990() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ddb990* b = static_cast<hkReferencedObject_00ddb990*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ddb990* b = static_cast<hkReferencedObject_00ddb990*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ddb990> struct hkArray_00ddb990 { T_00ddb990* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ddb990() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ddb990(hkFinishLoadedObjectFlag_00ddb990) {}
  ~hkArray_00ddb990() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ddb990), 24); }
  T_00ddb990& operator[](int i) { return m_data[i]; } const T_00ddb990& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ddb990* begin() { return m_data; }
  void pushBack(const T_00ddb990& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ddb990)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SC_00ddb990 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void ob(const char* n, const void* p, int f); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T_00ddb990> static inline void sa(SC_00ddb990* c, const char* nm, const hkArray_00ddb990<T_00ddb990>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ddb990)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00ddb990), s); } }struct Kl_00ddb990; extern const Kl_00ddb990 g_0157a584; struct Sx_00ddb990 : hkReferencedObject_00ddb990 { u32 z[4]; void cs(SC_00ddb990* c, const void* k) const __asm__("fn_00d80ec4"); }; struct St_00ddb990 : hkReferencedObject_00ddb990 { hkArray_00ddb990<u32> m_8, m_20, m_32; }; struct Sm_00ddb990 : Sx_00ddb990 { St_00ddb990* m_24; void* m_28; void cs(SC_00ddb990* c) const; }; void Sm_00ddb990::cs(SC_00ddb990* c) const { sa(c, "Stream", m_24->m_20); sa(c, "Stream", m_24->m_32); sa(c, "Stream", m_24->m_8); c->ob("DisplayMesh", m_28, 0); Sx_00ddb990::cs(c, &g_0157a584); }
// as ._ZNK11Sm_00ddb9902csEP11SC_00ddb990 00ddb990
