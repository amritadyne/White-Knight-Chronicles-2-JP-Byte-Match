// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; }
 void set(float a, float b, float c, float d = 0) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } void mul(const hkV& a) { const V4 z = {0,0,0,0}; q = vec_madd(q, a.q, z); } void rc(const hkV& s) { set(1.0f / s(0), 1.0f / s(1), 1.0f / s(2)); } void sa(float e) { union { V4 q; float r[4]; } t; t.r[0] = e; q = vec_splat(t.q, 0); } void sm(const hkV& a, float f) { mul4(f, a); } void m4(float f) { const V4 z = {0,0,0,0}; union { V4 q; float r[4]; } t; t.r[0] = f; q = vec_madd(q, vec_splat(t.q, 0), z); } void mul4(float f, const hkV& a) { const V4 z = {0,0,0,0}; union { V4 q; float r[4]; } t; t.r[0] = f; q = vec_madd(a.q, vec_splat(t.q, 0), z); } };
extern "C" float fn_01056b74(); static inline bool gf(float a, float b) { return a > b; } static inline bool lf(float a, float b) { return a < b; }
struct Ci { hkV m_s; int m_x, m_z; float m_min, m_max; hkBool m_p; }; struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s0(); }; struct HF : Sh { HF(int t) : Sh(t) {} virtual void h0(); };
struct SH : HF { int m_16, m_20; float m_24; hkBool m_28; u8 m_29; hkV m_32, m_48, m_64, m_80; SH(const Ci& c, u8 ty); virtual void t0(); };
SH::SH(const Ci& c, u8 ty) : HF(13) { m_29 = ty; m_16 = c.m_x; m_20 = c.m_z; m_28 = c.m_p; m_80.set(float((float)c.m_x - 1.0f), c.m_max - c.m_min, float(c.m_z - 1.0f), 0); m_80.mul(c.m_s); float mn = c.m_min, mx = c.m_max; if (mx < mn) { m_24 = -1.0f; m_80(1) = -1.0f; } else { m_24 = (c.m_max + c.m_min) * 0.5f * c.m_s(1); } hkV& sc = m_32; const hkV& cs = c.m_s; sc = cs; m_48.rc(cs); float f = fn_01056b74(); hkV v; union { V4 q; float r[4]; } t; t.r[0] = f; { const V4 z = {0,0,0,0}; v.q = vec_madd(sc.q, vec_splat(t.q, 0), z); } v(1) = 0; m_64 = v; }
// as ._ZN2SHC1ERK2Cih 00d97754
// as ._ZN2SHC2ERK2Cih 00d97924
