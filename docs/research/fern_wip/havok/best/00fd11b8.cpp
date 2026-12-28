#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(s, s, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const V4 g_0122ab30, g_0120e1d0, g_0120e230; static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } static inline V4 lp(V4 a, V4 b, float t) { V4 s = spl(t); V4 m = vec_sub(g_0122ab30, s); V4 r = vec_madd(m, a, z4()); return vec_madd(s, b, r); } static inline void l2(hkV& o, V4 a, V4 b, float t) { V4 s = spl(t); V4 m = vec_sub(g_0122ab30, s); V4 r = vec_madd(m, a, z4()); o.q = vec_madd(s, b, r); } struct Tf { hkV c0, c1, c2, c3; const hkV& col(int i) const { return (&c0)[i]; } hkV& col(int i) { return (&c0)[i]; } void sr(const hkV& q) __asm__("fn_01057334"); }; struct Ms { hkV m_0, m_16, m_32, m_48, m_64; }; static inline void rt(Tf* t, const hkV* v) { V4 c = vec_madd(vec_splat(v->q, 0), t->c0.q, z4()); c = vec_madd(vec_splat(v->q, 1), t->col(1).q, c); c = vec_madd(vec_splat(v->q, 2), t->col(2).q, c); hkV* w = &t->c3; w->q = vec_sub(w->q, c); }
static inline __attribute__((always_inline)) void fw_f(u32 mm, float t, float dt, u32 oo)  { const Ms* M = (const Ms*)mm; Tf* o = (Tf*)oo; const float u = (t - ((float*)&M->m_0)[3] + dt) * ((float*)&M->m_16)[3]; const V4 va = M->m_32.q, vb = M->m_48.q; V4 s = vec_add(va, vb); float d = x0(d3(s, s)); float e = d * -0.125f + 0.75f; e = e * (e * (e * (d * -0.5f)) + 1.5f); hkV q; const V4 h = vec_madd(s, spl(e), z4()); if (u < 0.5f) q.q = lp(va, h, u + u); else q.q = lp(h, vb, u + u - 1.0f); q.q = vec_madd(q.q, vec_splat(isq(d3(q.q, q.q)), 0), z4()); o->sr(q); o->col(3).q = lp(M->m_0.q, M->m_16.q, u); rt(o, &M->m_64); }
void f(u32 mm, float t, float dt, u32 oo) { fw_f(mm, t, dt, oo); }
// as ._Z1fjffj 00fd11b8
