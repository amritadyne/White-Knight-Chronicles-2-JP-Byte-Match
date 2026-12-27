#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
struct Tf { hkV c[4]; }; extern const V4 g_012175e0; static inline V4 zz() { const V4 z = {0,0,0,0}; return z; } static inline void mu(hkV& o, const hkV& a, const hkV& b) { o.q = vec_madd(a.q, b.q, zz()); } static inline void ma(hkV& o, const hkV& a, const hkV& b) { o.q = vec_madd(a.q, b.q, o.q); } static inline void ad(hkV& o, const hkV& a, const hkV& b) { o.q = vec_add(a.q, b.q); } static inline void su(hkV& o, const hkV& a, const hkV& b) { o.q = vec_sub(a.q, b.q); } static inline void abs_(hkV& o, const hkV& a) { o.q = vec_andc(a.q, g_012175e0); } static inline void sa(hkV& o, float f) { union { V4 q; float f[4]; } k; k.f[0] = f; o.q = vec_splat(k.q, 0); }
struct Aa { hkV a, b; }; struct BS { u32 z[4]; float m_16; u32 y[3]; hkV m_32, m_48; void g(const Tf& t, float r, Aa& o) const; }; static inline void ab(Aa& o, const Tf& t, const hkV& h, const hkV& c, float r) { const hkV& c0 = t.c[0]; const hkV& c1 = t.c[1]; const hkV& c2 = t.c[2]; hkV x; x.q = vec_splat(h.q, 0); mu(x, x, c0); hkV y; y.q = vec_splat(h.q, 1); mu(y, y, c1); hkV w; w.q = vec_splat(h.q, 2); mu(w, w, c2); abs_(x, x); abs_(y, y); abs_(w, w); hkV rr; sa(rr, r); ad(x, x, y); ad(w, w, rr); hkV e; ad(e, x, w); hkV m; m.q = vec_madd(vec_splat(c.q, 0), c0.q, t.c[3].q); m.q = vec_madd(vec_splat(c.q, 1), c1.q, m.q); m.q = vec_madd(vec_splat(c.q, 2), c2.q, m.q); hkV n; n.q = vec_sub(zz(), e.q); ad(o.b, e, m); ad(o.a, n, m); }
void BS::g(const Tf& t, float r, Aa& o) const { ab(o, t, m_32, m_48, r + m_16); }
// as ._ZNK2BS1gERK2TffR2Aa 00d8e9e8