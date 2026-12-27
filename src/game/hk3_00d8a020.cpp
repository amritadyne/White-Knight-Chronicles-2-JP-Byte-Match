// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d8a020 { char m_bool; hkBool_00d8a020() {} hkBool_00d8a020(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d8a020 { int m_finishing; };
struct hkThreadMemory_00d8a020 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d8a020* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d8a020 {  virtual ~hkBaseObject_00d8a020() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d8a020 : hkBaseObject_00d8a020 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d8a020() { m_referenceCount = 1; } 
    hkReferencedObject_00d8a020(hkFinishLoadedObjectFlag_00d8a020) {}
    virtual ~hkReferencedObject_00d8a020() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d8a020* b = static_cast<hkReferencedObject_00d8a020*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d8a020* b = static_cast<hkReferencedObject_00d8a020*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d8a020> struct hkArray_00d8a020 { T_00d8a020* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d8a020() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d8a020(hkFinishLoadedObjectFlag_00d8a020) {}
  ~hkArray_00d8a020() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d8a020), 24); }
  T_00d8a020& operator[](int i) { return m_data[i]; } const T_00d8a020& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d8a020* begin() { return m_data; }
  void pushBack(const T_00d8a020& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d8a020)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d8a020 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00d8a020 { hkV_00d8a020 c[4]; };struct In_00d8a020; struct Cd_00d8a020 { u32 a, b; const Tf_00d8a020* m_8; }; struct Ou_00d8a020 { hkV_00d8a020 m_0; float m_16; int m_20; u32 y[2]; u32 m_32[8]; int m_64; Ou_00d8a020() { m_16 = 1.0f; m_20 = -1; m_32[0] = 0xffffffff; m_64 = 0; } }; struct Co_00d8a020 { virtual void a(const Cd_00d8a020& c, const Ou_00d8a020& o); float m_4; }; static inline void rt(hkV_00d8a020& o, const Tf_00d8a020& t, const hkV_00d8a020& v) { const V4 z = {0,0,0,0}; V4 a = vec_madd(vec_splat(v.q, 0), t.c[0].q, z); a = vec_madd(vec_splat(v.q, 1), t.c[1].q, a); o.q = vec_madd(vec_splat(v.q, 2), t.c[2].q, a); } struct PB_00d8a020 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual hkBool_00d8a020 r(const In_00d8a020& i, Ou_00d8a020& o) const; }; struct PS_00d8a020 : PB_00d8a020 { void c(const In_00d8a020& i, const Cd_00d8a020& c, Co_00d8a020& k) const; };
void PS_00d8a020::c(const In_00d8a020& i, const Cd_00d8a020& c, Co_00d8a020& k) const { Ou_00d8a020 o; o.m_16 = k.m_4; const PB_00d8a020& s = *this; if (s.r(i, o)) { rt(o.m_0, *c.m_8, o.m_0); k.a(c, o); } }
// as ._ZNK11PS_00d8a0201cERK11In_00d8a020RK11Cd_00d8a020R11Co_00d8a020 00d8a020
