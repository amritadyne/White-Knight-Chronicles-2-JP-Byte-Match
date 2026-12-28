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
struct hkV { V4 q; __attribute__((always_inline)) void fw_sl(u32 a_, const hkV& b, float t); float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 dt3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const V4 g_0120e230, g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } static inline V4 dt4(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(s, s, 4)); } extern "C" { float fn_00c8c8c8(float); float fn_00a77688(float); } static inline float fsq(float x) { float r; __asm__("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; } static inline V4 dr(const hkV& a, const hkV& b) { V4 m = vec_madd(a.q, b.q, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(s, s, 4)); } static inline void sm(hkV& o, V4 r, const hkV& a) { o.q = vec_madd(a.q, r, z4()); } static inline void am(hkV& o, V4 r, const hkV& a) { o.q = vec_madd(a.q, r, o.q); } static inline float fab(float x) { return __builtin_fabsf(x); } static inline float ac(float x) { if (fab(x) >= 1.0f) return x > 0.0f ? 0.0f : 3.14159274f; return fn_00a77688(x); }
inline void hkV::fw_sl(u32 a_, const hkV& b, float t)  { const hkV& a = *(const hkV*)a_; float d = x0(dt4(a.q, b.q)); float s = 1.0f; if (d < 0.0f) { d = -d; s = -1.0f; } hkV o; if (d < 0.999f) { const float th = ac(d); const float r = 1.0f / fsq(1.0f - d * d); const float tt = th * t; const float ta = fn_00c8c8c8(th - tt) * r; const float tb = fn_00c8c8c8(tt) * r * s; sm(o, spl(ta), a); am(o, spl(tb), b); } else { const float ta = 1.0f - t; const float tb = t * s; sm(o, spl(ta), a); am(o, spl(tb), b); } q = vec_madd(o.q, vec_splat(isq(dt4(o.q, o.q)), 0), z4()); }
void f(hkV* self, u32 a_, u32 b, float t) { (self)->fw_sl(a_, *(const hkV*)b, t); }
// as ._Z1fP3hkVjjf 00c8b000
