// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cda0f0 { char m_bool; hkBool_00cda0f0() {} hkBool_00cda0f0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cda0f0 { int m_finishing; };
struct hkThreadMemory_00cda0f0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cda0f0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cda0f0 {  virtual ~hkBaseObject_00cda0f0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cda0f0 : hkBaseObject_00cda0f0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cda0f0() { m_referenceCount = 1; } 
    hkReferencedObject_00cda0f0(hkFinishLoadedObjectFlag_00cda0f0) {}
    virtual ~hkReferencedObject_00cda0f0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cda0f0* b = static_cast<hkReferencedObject_00cda0f0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cda0f0* b = static_cast<hkReferencedObject_00cda0f0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cda0f0> struct hkArray_00cda0f0 { T_00cda0f0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cda0f0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cda0f0(hkFinishLoadedObjectFlag_00cda0f0) {}
  ~hkArray_00cda0f0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cda0f0), 24); }
  T_00cda0f0& operator[](int i) { return m_data[i]; } const T_00cda0f0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cda0f0* begin() { return m_data; }
  void pushBack(const T_00cda0f0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cda0f0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00cda0f0 { int sz() const __asm__("fn_00c92bb8"); }; struct Rg_00cda0f0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual const Cl_00cda0f0* g(const void* o); }; struct MM_00cda0f0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual void o15(); virtual void o16(); virtual int s(int n); }; extern MM_00cda0f0* g_01557290; struct SC_00cda0f0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); u32 z[2]; Rg_00cda0f0* m_12; hkBool_00cda0f0 m_16; void ao(const hkReferencedObject_00cda0f0* o, int f); };
void SC_00cda0f0::ao(const hkReferencedObject_00cda0f0* o, int f) { if (!(f & 1)) { int s = o->m_memSizeAndFlags & 0x7fff; if (s == 0) if (m_16) { const Cl_00cda0f0* c = m_12->g(o); if (c != 0) s = c->sz(); } const int u = g_01557290->s(s); ar(0, 0, o, s, u); } }
// as ._ZN11SC_00cda0f02aoEPK27hkReferencedObject_00cda0f0i 00cda0f0
