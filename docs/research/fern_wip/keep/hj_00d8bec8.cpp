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
struct hkV { V4 q; hkV() {} hkV(const hkV& o) { q = o.q; } void operator=(const hkV& o) { q = o.q; } }; static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const vector unsigned int g_01217390; struct Tr { hkV c0, c1, c2, c3; hkV& g(int i) { return (&c0)[i]; } const hkV& g(int i) const { return (&c0)[i]; } Tr() {} Tr(const Tr& o) { const V4 a = o.g(0).q; const V4 b = o.g(1).q; const V4 d = o.g(2).q; const V4 e = o.g(3).q; g(0).q = a; g(1).q = b; g(2).q = d; g(3).q = e; } }; struct Sh { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual void s14(); virtual void s15(); virtual void gv(const void* i, int n, hkV* v) const; }; struct Ct : hkReferencedObject { u32 z[4]; Sh* m_24; u32 y; Tr m_32; void gv(const void* i, int n, hkV* v) const; }; static inline void tp(hkV& o, const Tr& t, const hkV& v) { V4 b = v.q; V4 r = vec_madd(vec_splat(b, 0), t.g(0).q, t.g(3).q); r = vec_madd(vec_splat(b, 1), t.g(1).q, r); r = vec_madd(vec_splat(b, 2), t.g(2).q, r); o.q = vec_sel(r, b, g_01217390); } void Ct::gv(const void* i, int n, hkV* v) const { m_24->gv(i, n, v); const Tr t = m_32; int k = n - 1; hkV* p = &v[n - 1]; do { hkV& w = *p; p--; tp(w, t, w); k--; } while (k >= 0); }
// as ._ZNK2Ct2gvEPKviP3hkV 00d8bec8