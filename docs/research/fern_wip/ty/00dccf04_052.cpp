// flags: -O3 -fno-strict-aliasing -fno-exceptions
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dccf04 { char m_bool; hkBool_00dccf04() {} hkBool_00dccf04(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dccf04 { int m_finishing; };
struct hkThreadMemory_00dccf04 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dccf04* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dccf04 { hkBaseObject_00dccf04() { }  hkBaseObject_00dccf04(int) {} virtual ~hkBaseObject_00dccf04() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dccf04 : hkBaseObject_00dccf04 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dccf04() : m_referenceCount(1) {} hkReferencedObject_00dccf04(const hkReferencedObject_00dccf04&) { m_referenceCount = 1; }
    hkReferencedObject_00dccf04(hkFinishLoadedObjectFlag_00dccf04) {}
    virtual ~hkReferencedObject_00dccf04() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dccf04* b = static_cast<hkReferencedObject_00dccf04*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dccf04* b = static_cast<hkReferencedObject_00dccf04*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dccf04> struct hkArray_00dccf04 { T_00dccf04* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dccf04() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dccf04(hkFinishLoadedObjectFlag_00dccf04) {}
  ~hkArray_00dccf04() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dccf04), 24); }
  T_00dccf04& operator[](int i) { return m_data[i]; } const T_00dccf04& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dccf04* begin() { return m_data; }
  void pushBack(const T_00dccf04& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dccf04)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct In_00dccf04; struct Ou_00dccf04; struct Sh_00dccf04 { u32 z[4]; const Sh_00dccf04* m_16; u32 y; const Sh_00dccf04* m_24; }; struct Cd_00dccf04 { const Sh_00dccf04* m_0; u32 m_4; const void* m_8; const Cd_00dccf04* m_12; }; struct Ag_00dccf04 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void p(const Cd_00dccf04& a, const Cd_00dccf04& b, const In_00dccf04& i, Ou_00dccf04& o); }; struct BA_00dccf04 { u32 z[3]; Ag_00dccf04* m_12; union { Ag_00dccf04* m_16; u32 m_16u; }; Ag_00dccf04* at1() { return m_16; } static void ds(Ag_00dccf04* g, const Cd_00dccf04& a, const Cd_00dccf04& b, const In_00dccf04& i, Ou_00dccf04& o) { g->p(a, b, i, o); } void p(const Cd_00dccf04& a, const Cd_00dccf04& b, const In_00dccf04& i, Ou_00dccf04& o); };
void BA_00dccf04::p(const Cd_00dccf04& b, const Cd_00dccf04& a, const In_00dccf04& i, Ou_00dccf04& o) { const Sh_00dccf04* s = a.m_0; Cd_00dccf04 c; c.m_8 = a.m_8; c.m_12 = &a; c.m_0 = s->m_16; c.m_4 = (u32)-1; m_12->p(c, b, i, o); if (m_16) { c.m_0 = s->m_24; c.m_4 = 0; unsigned long long h = (u32)m_16; ((Ag_00dccf04*)(u32)h)->p(c, b, i, o); } }
