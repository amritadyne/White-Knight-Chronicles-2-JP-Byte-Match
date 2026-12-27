// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd1e58 { char m_bool; hkBool_00dd1e58() {} hkBool_00dd1e58(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd1e58 { int m_finishing; };
struct hkThreadMemory_00dd1e58 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd1e58* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd1e58 {  virtual ~hkBaseObject_00dd1e58() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd1e58 : hkBaseObject_00dd1e58 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd1e58() { m_referenceCount = 1; } 
    hkReferencedObject_00dd1e58(hkFinishLoadedObjectFlag_00dd1e58) {}
    virtual ~hkReferencedObject_00dd1e58() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd1e58* b = static_cast<hkReferencedObject_00dd1e58*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd1e58* b = static_cast<hkReferencedObject_00dd1e58*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd1e58> struct hkArray_00dd1e58 { T_00dd1e58* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd1e58() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd1e58(hkFinishLoadedObjectFlag_00dd1e58) {}
  ~hkArray_00dd1e58() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd1e58), 24); }
  T_00dd1e58& operator[](int i) { return m_data[i]; } const T_00dd1e58& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd1e58* begin() { return m_data; }
  void pushBack(const T_00dd1e58& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd1e58)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dd1e58 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00dd1e58 { hkV_00dd1e58 c[4]; void mul(const Tf_00dd1e58& a, const Tf_00dd1e58& b) __asm__("fn_00c89860"); }; struct Sh_00dd1e58 { u32 z[5]; const Sh_00dd1e58* m_20; u32 y[6]; Tf_00dd1e58 m_48; }; struct Cd_00dd1e58 { const Sh_00dd1e58* m_0; u32 m_4; const Tf_00dd1e58* m_8; const Cd_00dd1e58* m_12; Cd_00dd1e58(const Cd_00dd1e58* p, const Tf_00dd1e58* t) { m_12 = p; m_8 = t; } void ss(const Sh_00dd1e58* s, u32 k) { m_0 = s; m_4 = k; } }; struct Co_00dd1e58 { hkBool_00dd1e58 m_4; Co_00dd1e58() : m_4(false) {} virtual ~Co_00dd1e58() {} virtual void a(const Cd_00dd1e58& a, const Cd_00dd1e58& b); }; struct Fc_00dd1e58 : Co_00dd1e58 { Co_00dd1e58* m_8; Fc_00dd1e58(Co_00dd1e58* c) : m_8(c) {} virtual void a(const Cd_00dd1e58& a, const Cd_00dd1e58& b); }; struct Ag_00dd1e58 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void p(const Cd_00dd1e58& a, const Cd_00dd1e58& b, void* c, Co_00dd1e58& d); }; struct TA_00dd1e58 { u32 z[3]; Ag_00dd1e58* m_12; void p(const Cd_00dd1e58& a, const Cd_00dd1e58& b, void* i, Co_00dd1e58& r); };
void TA_00dd1e58::p(const Cd_00dd1e58& a, const Cd_00dd1e58& b, void* i, Co_00dd1e58& r) { Fc_00dd1e58 f(&r); const Sh_00dd1e58* s = b.m_0; Tf_00dd1e58 t; t.mul(*b.m_8, s->m_48); Cd_00dd1e58 d(&b, &t); d.ss(s->m_20, 0);  m_12->p(d, a, i, f); }
// as ._ZN11TA_00dd1e581pERK11Cd_00dd1e58S2_PvR11Co_00dd1e58 00dd1e58
