#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline float d3(const V4& a, const V4& b) { V4 m = vec_madd(a, b, z4()); union { V4 q; float f[4]; } u; u.q = vec_add(vec_add(m, vec_sld(m, m, 8)), vec_sld(m, m, 4)); return u.f[0]; }  static inline V4 VV(const V4& v) { return v; } static inline V4 VV(const hkV& v) { return v.q; } extern const hkV one __asm__("g_012188a0"); static inline V4 ip(const V4& a, const V4& b, float t) { union { V4 q; float f[4]; } u; u.f[0] = t; V4 o = one.q; V4 s = vec_splat(u.q, 0); return vec_madd(s, b, vec_madd(vec_sub(o, s), a, z4())); } static inline V4 sp(float t) { union { V4 q; float f[4]; } u; u.f[0] = t; return vec_splat(u.q, 0); }
hkBool f(const hkV& a, const hkV& b, int n, const hkV* pl, float& lo, float& hi) { hkV q = b; hkV p = a; for (int i = 0; i < n; i++) { hkV c = pl[i]; const float da = d3(c.q, p.q) + c(3); const float db = d3(c.q, q.q) + c(3); if (da >= 0.0f && db >= 0.0f) return false; if (da * db < 0.0f) { const float t = da / (da - db); hkV r; r.q = ip(p.q, q.q, t); if (da > 0.0f) p.q = VV(r); else q.q = VV(r); } } V4 d = vec_sub(b.q, a.q); const float m = d3(d, d); const float l = d3(vec_sub(p.q, a.q), d); const float h = d3(vec_sub(q.q, a.q), d); lo = l / m; hi = h / m; return true; }
// as ._Z1fRK3hkVS1_iPS0_RfS3_ 00da0348