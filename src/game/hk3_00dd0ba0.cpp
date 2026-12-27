// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd0ba0 { char m_bool; hkBool_00dd0ba0() {} hkBool_00dd0ba0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd0ba0 { int m_finishing; };
struct hkThreadMemory_00dd0ba0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd0ba0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd0ba0 { hkBaseObject_00dd0ba0() { }  hkBaseObject_00dd0ba0(int) {} virtual ~hkBaseObject_00dd0ba0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd0ba0 : hkBaseObject_00dd0ba0 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dd0ba0() { m_referenceCount = 1; } 
    hkReferencedObject_00dd0ba0(hkFinishLoadedObjectFlag_00dd0ba0) {}
    virtual ~hkReferencedObject_00dd0ba0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd0ba0* b = static_cast<hkReferencedObject_00dd0ba0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd0ba0* b = static_cast<hkReferencedObject_00dd0ba0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd0ba0> struct hkArray_00dd0ba0 { T_00dd0ba0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd0ba0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd0ba0(hkFinishLoadedObjectFlag_00dd0ba0) {}
  ~hkArray_00dd0ba0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd0ba0), 24); }
  T_00dd0ba0& operator[](int i) { return m_data[i]; } const T_00dd0ba0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd0ba0* begin() { return m_data; }
  void pushBack(const T_00dd0ba0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd0ba0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dd0ba0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00dd0ba0 { hkV_00dd0ba0 c[4]; };struct Sh_00dd0ba0 { u32 z[3]; int m_12; u32 y; Sh_00dd0ba0* m_20; u32 x[6]; Tf_00dd0ba0 m_48; }; struct Cd_00dd0ba0 { const Sh_00dd0ba0* m_0; u32 m_4; const Tf_00dd0ba0* m_8; const Cd_00dd0ba0* m_12; Cd_00dd0ba0(const Tf_00dd0ba0* t, const Cd_00dd0ba0* p) { m_12 = p; m_8 = t; } void s(const Sh_00dd0ba0* h, u32 k) { m_0 = h; m_4 = k; } }; struct In_00dd0ba0; typedef void (*Fp)(const Cd_00dd0ba0& a, const Cd_00dd0ba0& b, const In_00dd0ba0& i, void* m, void* o); struct Fe_00dd0ba0 { Fp f[3]; Fp f3; u8 h, j; }; struct Di_00dd0ba0 { u8 z[416]; u8 m_416[64][32]; Fe_00dd0ba0 m_2464[4]; const Fe_00dd0ba0& ge(int a, int b) const { return *(m_2464 + m_416[a][b]); } }; struct In_00dd0ba0 { const Di_00dd0ba0* m_0; }; extern "C" void fn_00c89860(Tf_00dd0ba0& o, const Tf_00dd0ba0& a, const Tf_00dd0ba0& b);
void f_00dd0ba0(const Cd_00dd0ba0& a, const Cd_00dd0ba0& b, const In_00dd0ba0& i, void* m, void* o) { const Sh_00dd0ba0* s = a.m_0; Tf_00dd0ba0 t; fn_00c89860(t, *a.m_8, s->m_48); Cd_00dd0ba0 c(&t, &a); c.s(s->m_20, 0); const Di_00dd0ba0* d = i.m_0; const Fe_00dd0ba0& e = d->ge(c.m_0->m_12, b.m_0->m_12); e.f3(c, b, i, m, o); }
// as ._Z10f_00dd0ba0RK11Cd_00dd0ba0S1_RK11In_00dd0ba0PvS5_ 00dd0ba0
