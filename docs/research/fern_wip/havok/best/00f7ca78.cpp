#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 g_0120e230_K() { const V4 z = {0.5f,0.5f,0.5f,0.5f}; return z; }  extern const V4 g_0120e1d0_K __asm__("g_0120e1d0");  static const V4 g_0120e210_K = {0.0f,0.0f,0.0f,1.0f};  static inline V4 g_012288e0_K() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }  extern float g_0141e160[8]; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 hf = g_0120e230_K(); V4 on = g_0120e1d0_K; V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, hf, z); V4 e = vec_madd(vec_nmsub(l, rr, on), h, r); return vec_sel(e, z, m); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline V4 d4(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(s, s, 4)); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } struct Ep { u32 z[6]; float e; }; static inline Ep& eps() { return *(Ep*)g_0141e160; } static inline V4 ls(float w) { union { V4 q; float f[4]; } u; u.f[0] = w; return u.q; } static inline float d2(const hkV& a, const hkV& b) { return x0(d4(a.q, b.q)); } static inline void mul(V4& q, float f) { q = vec_madd(q, spl(f), z4()); } static inline void lv(hkV& o, const hkV& a, V4 q, V4 t) { V4 r = vec_madd(vec_sub(g_012288e0_K(), vec_splat(t, 0)), a.q, z4()); r = vec_madd(vec_splat(t, 0), q, r); vec_st(r, 0, &o.q); } static inline void lp(hkV& o, const hkV& a, const hkV& b, V4 t) { V4 s = vec_splat(t, 0); V4 r = vec_madd(vec_sub(g_012288e0_K(), s), a.q, z4()); r = vec_madd(s, b.q, r); o.q = r; } struct Qs { hkV t, r, s; }; static inline void bf(Qs& o, const Qs& a, const Qs& b, V4 t) { lp(o.t, a.t, b.t, t); const hkV* ar = &a.r; const hkV* br = &b.r; V4 q = br->q; const float d = x0(d4(ar->q, q)); if (d < 0.0f) mul(q, -1.0f); lv(o.r, *ar, q, t); lp(o.s, a.s, b.s, t); hkV& q2 = o.r; union { V4 q; float f[4]; } dt; const float e = eps().e; dt.q = d4(q2.q, q2.q); if (dt.f[0] < e) q2.q = g_0120e210_K; else { V4 v = q2.q; V4 l = isq(d4(v, v)); q2.q = vec_madd(v, vec_splat(l, 0), z4()); } } 
void f(u32 n, const Qs* a, const Qs* b, float w, Qs* o) { V4 tl = ls(w); for (u32 i = 0; i < n; i++) { Qs& oo = o[i]; bf(oo, a[i], b[i], tl); } }
// as ._Z1fjPK2QsS1_fPS_ 00f7ca78