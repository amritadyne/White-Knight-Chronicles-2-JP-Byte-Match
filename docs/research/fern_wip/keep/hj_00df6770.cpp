#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
struct hkV { V4 q; }; static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } struct Ab { hkV mn, mx; }; struct Sh { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ga(const V4* t, float r, Ab& a) const; }; extern const V4 g_015571c0[]; struct E { u32 z[92]; hkV m_368; u32 y[4]; float m_400; }; static inline float mxf(float a, float b) { return (float)__fsel(a - b, a, b); } static inline void sb(hkV& o, const hkV& a, const hkV& b) { o.q = vec_sub(a.q, b.q); } static inline float l3(const hkV& a) { return x0(dt3(a.q, a.q)); } void f(E* e, Sh* s, hkV& x) { Ab a; s->ga(g_015571c0, 0.0f, a); x.q = vec_sub(a.mx.q, a.mn.q); hkV lo, hi; lo.q = vec_sub(a.mn.q, e->m_368.q); hi.q = vec_sub(a.mx.q, e->m_368.q); e->m_400 = __fsqrts(mxf(l3(lo), l3(hi))); }
// as ._Z1fP1EP2ShR3hkV 00df6770