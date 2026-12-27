// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de5250 { char m_bool; hkBool_00de5250() {} hkBool_00de5250(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de5250 { int m_finishing; };
struct hkThreadMemory_00de5250 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de5250* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de5250 { hkBaseObject_00de5250() {} virtual ~hkBaseObject_00de5250() ; virtual void __first_virtual(); };
struct hkReferencedObject_00de5250 : hkBaseObject_00de5250 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00de5250() { m_referenceCount = 1; } hkReferencedObject_00de5250(const hkReferencedObject_00de5250&) { m_referenceCount = 1; }
    hkReferencedObject_00de5250(hkFinishLoadedObjectFlag_00de5250) {}
    virtual ~hkReferencedObject_00de5250() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de5250* b = static_cast<hkReferencedObject_00de5250*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de5250* b = static_cast<hkReferencedObject_00de5250*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de5250> struct hkArray_00de5250 { T_00de5250* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de5250() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de5250(hkFinishLoadedObjectFlag_00de5250) {}
  ~hkArray_00de5250() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de5250), 24); }
  T_00de5250& operator[](int i) { return m_data[i]; } const T_00de5250& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de5250* begin() { return m_data; }
  void pushBack(const T_00de5250& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de5250)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00de5250 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const V4 g_0120e230; extern const V4 g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = dt3(l_, l_); return x0(vec_madd(isq(l), l, z)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct CV_00de5250; struct Ab_00de5250 { hkV_00de5250 m_0, m_16; }; struct Tr_00de5250; extern const Tr_00de5250 idv __asm__("lbl_015571c0"); struct Sh_00de5250 { virtual ~Sh_00de5250(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();virtual void ga(const Tr_00de5250& t, float f, Ab_00de5250& o) const; virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5();virtual void gs(const hkV_00de5250& d, CV_00de5250& o) const; }; struct CV_00de5250 : hkV_00de5250 { int gw() const { union { V4 q; u32 i[4]; } u; u.q = q; return u.i[3] & ~0x3f000000; } void sw(int w) { union { V4 q; u32 i[4]; } u; u.q = q; u.i[3] = w | 0x3f000000; q = u.q; } }; struct CL_00de5250 { u32 z[8]; hkV_00de5250 m_32, m_48; u8 m_64; hkArray_00de5250<Sh_00de5250*> m_68; void gs(const hkV_00de5250& d, CV_00de5250& o) const; };
void CL_00de5250::gs(const hkV_00de5250& d, CV_00de5250& o) const { CV_00de5250& p = *(CV_00de5250*)(hkV_00de5250*)&o; float m = -3.40282e+38f; int k = 0; for (int i = 0; i < m_68.getSize(); i++) { CV_00de5250 v; m_68[i]->gs(d, v); const float t = x0(dt3(v.q, d.q)); if (t > m) { m = t; k = i; (hkV_00de5250&)o = v; } } p.sw((k << 8) + o.gw()); }
// as ._ZNK11CL_00de52502gsERK12hkV_00de5250R11CV_00de5250 00de5250
