#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d36fe8 { char m_bool; hkBool_00d36fe8() {} hkBool_00d36fe8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d36fe8 { int m_finishing; };
struct hkThreadMemory_00d36fe8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d36fe8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d36fe8 {  virtual ~hkBaseObject_00d36fe8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d36fe8 : hkBaseObject_00d36fe8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d36fe8() { m_referenceCount = 1; } 
    hkReferencedObject_00d36fe8(hkFinishLoadedObjectFlag_00d36fe8) {}
    virtual ~hkReferencedObject_00d36fe8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d36fe8* b = static_cast<hkReferencedObject_00d36fe8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d36fe8* b = static_cast<hkReferencedObject_00d36fe8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d36fe8> struct hkArray_00d36fe8 { T_00d36fe8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d36fe8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d36fe8(hkFinishLoadedObjectFlag_00d36fe8) {}
  ~hkArray_00d36fe8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d36fe8), 24); }
  T_00d36fe8& operator[](int i) { return m_data[i]; } const T_00d36fe8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d36fe8* begin() { return m_data; }
  void pushBack(const T_00d36fe8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d36fe8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d36fe8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const V4 g_0120e230; extern const V4 g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = dt3(l_, l_); return x0(vec_madd(isq(l), l, z)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Nd_00d36fe8 { Nd_00d36fe8* nx; u32 a[3]; V4 v; }; struct Hd_00d36fe8 { Nd_00d36fe8* d; int n; void gt(volatile V4* o_c) const { V4* o = (V4*)o_c; for (const Nd_00d36fe8* p = d; p; p = p->nx) *o++ = p->v; } }; struct Va_00d36fe8 { V4* d; int n; int c; Va_00d36fe8() { d = 0; n = 0; c = 0x80000000; } ~Va_00d36fe8() { if (c >= 0) TM->deallocateChunk(d, c * 16, 24); } V4* bg() { return d; } V4& at(int i) { return d[i]; } void rr(int k_, int s) __asm__("fn_00c86700"); void ss(int k) { if ((c & 0x3fffffff) < k) { const int c2 = (c & 0x3fffffff) * 2; rr(k < c2 ? c2 : k, 16); } n = k; } }; struct Ex_00d36fe8 { u32 a; int n; }; extern "C" void fn_00d739d8(Va_00d36fe8& a, Ex_00d36fe8& o); extern "C" void fn_00d73d20(Ex_00d36fe8& e, const hkV_00d36fe8& d, hkV_00d36fe8& o); struct Ge_00d36fe8 { u32 z[5]; Hd_00d36fe8 m_20; u32 y[10]; Ex_00d36fe8 m_68; }; struct CG_00d36fe8 { u32 z[2]; Ge_00d36fe8* m_8; float sd(const hkV_00d36fe8& v) const; };
float CG_00d36fe8::sd(const hkV_00d36fe8& v) const { const V4 z = {0,0,0,0}; hkV_00d36fe8 m; m.q = vec_sub(z, v.q); Ge_00d36fe8* g = m_8; Ex_00d36fe8& e = g->m_68; if (e.n == 0) { const Hd_00d36fe8& h = g->m_20; Va_00d36fe8 a; a.ss(h.n); h.gt(a.d); fn_00d739d8(a, e); } hkV_00d36fe8 o; fn_00d73d20(e, m, o); return x0(vec_add(dt3(v.q, o.q), vec_splat(v.q, 3))); }
// as ._ZNK11CG_00d36fe82sdERK12hkV_00d36fe8 00d36fe8
