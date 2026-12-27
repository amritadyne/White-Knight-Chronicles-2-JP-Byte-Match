// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00da4d08 { char m_bool; hkBool_00da4d08() {} hkBool_00da4d08(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00da4d08 { int m_finishing; };
struct hkThreadMemory_00da4d08 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00da4d08* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00da4d08 {  virtual ~hkBaseObject_00da4d08() ; virtual void __first_virtual(); };
struct hkReferencedObject_00da4d08 : hkBaseObject_00da4d08 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00da4d08() { m_referenceCount = 1; } hkReferencedObject_00da4d08(const hkReferencedObject_00da4d08&) { m_referenceCount = 1; }
    hkReferencedObject_00da4d08(hkFinishLoadedObjectFlag_00da4d08) {}
    virtual ~hkReferencedObject_00da4d08() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da4d08* b = static_cast<hkReferencedObject_00da4d08*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00da4d08* b = static_cast<hkReferencedObject_00da4d08*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00da4d08> struct hkArray_00da4d08 { T_00da4d08* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00da4d08() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00da4d08(hkFinishLoadedObjectFlag_00da4d08) {}
  ~hkArray_00da4d08() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00da4d08), 24); }
  T_00da4d08& operator[](int i) { return m_data[i]; } const T_00da4d08& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00da4d08* begin() { return m_data; }
  void pushBack(const T_00da4d08& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00da4d08)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SC_00da4d08 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void ob(const char* n, const void* p, int f); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T_00da4d08> static inline void sa(SC_00da4d08* c, const char* nm, const hkArray_00da4d08<T_00da4d08>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00da4d08)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00da4d08), s); } }struct E_00da4d08 { u32 a, b; void* m_8; }; struct Ag_00da4d08 { u32 z[3]; hkArray_00da4d08<E_00da4d08> m_12; }; 
void f_00da4d08(Ag_00da4d08& a, SC_00da4d08& c) { const hkArray_00da4d08<E_00da4d08>& r = a.m_12; sa(&c, "AgentPtrs", r); int p = (int)r.m_data; const int e = p + r.m_size * 12; for (; p != e; p += 12) { const E_00da4d08* q = (const E_00da4d08*)p; if (q->m_8) c.ob("Agent", q->m_8, 0); } }
// as ._Z10f_00da4d08R11Ag_00da4d08R11SC_00da4d08 00da4d08
