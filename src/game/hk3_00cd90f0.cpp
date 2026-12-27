// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cd90f0 { char m_bool; hkBool_00cd90f0() {} hkBool_00cd90f0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cd90f0 { int m_finishing; };
struct hkThreadMemory_00cd90f0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cd90f0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cd90f0 {  virtual ~hkBaseObject_00cd90f0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cd90f0 : hkBaseObject_00cd90f0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cd90f0() { m_referenceCount = 1; } 
    hkReferencedObject_00cd90f0(hkFinishLoadedObjectFlag_00cd90f0) {}
    virtual ~hkReferencedObject_00cd90f0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cd90f0* b = static_cast<hkReferencedObject_00cd90f0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cd90f0* b = static_cast<hkReferencedObject_00cd90f0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cd90f0> struct hkArray_00cd90f0 { T_00cd90f0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cd90f0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cd90f0(hkFinishLoadedObjectFlag_00cd90f0) {}
  ~hkArray_00cd90f0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cd90f0), 24); }
  T_00cd90f0& operator[](int i) { return m_data[i]; } const T_00cd90f0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cd90f0* begin() { return m_data; }
  void pushBack(const T_00cd90f0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cd90f0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00cd90f0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const V4 g_0120e230; extern const V4 g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = dt3(l_, l_); return x0(vec_madd(isq(l), l, z)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct LF_00cd90f0; struct Co_00cd90f0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void ad(const LF_00cd90f0& f, float d); }; struct Tf_00cd90f0 { V4 r[3]; hkV_00cd90f0 m_48; }; extern "C" void fn_00c8e19c(hkV_00cd90f0& o, const Tf_00cd90f0& t, const hkV_00cd90f0& p); struct LF_00cd90f0 : hkReferencedObject_00cd90f0 { virtual void l0(); virtual void l1(); virtual void l2(); virtual void nb(const hkV_00cd90f0& p, float r, Co_00cd90f0& c) const; Tf_00cd90f0 m_16 __attribute__((aligned(16))); hkArray_00cd90f0<LF_00cd90f0*> m_80; };
void LF_00cd90f0::nb(const hkV_00cd90f0& p, float r, Co_00cd90f0& c) const { const Tf_00cd90f0& t = m_16; const float l = lq(vec_sub(p.q, t.m_48.q)); if (l <= r) c.ad(*this, l); const hkArray_00cd90f0<LF_00cd90f0*>& h = m_80; if (h.getSize() > 0) { hkV_00cd90f0 q; fn_00c8e19c(q, t, p); for (int i = 0; i < h.getSize(); i++) h[i]->nb(q, r, c); } }
// as ._ZNK11LF_00cd90f02nbERK12hkV_00cd90f0fR11Co_00cd90f0 00cd90f0
