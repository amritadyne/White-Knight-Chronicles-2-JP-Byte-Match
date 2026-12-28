#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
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
template <class T> struct hkArray { T* m_data; u32 m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const V4 g_0120e230; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); } extern const VB g_0121bb60, g_0121bb70; static inline V4 crx(V4 a, V4 b) { V4 x1 = vec_perm(a, a, g_0121bb70), y1 = vec_perm(b, b, g_0121bb60); V4 x0 = vec_perm(a, a, g_0121bb60), y0 = vec_perm(b, b, g_0121bb70); return vec_nmsub(x1, y1, vec_madd(x0, y0, z4())); } struct Tf { hkV c[3]; hkV t; hkV& g(int i) { return c[i]; } }; struct RC { u32 z[8]; Tf a; Tf b; u32 k[4]; hkV m[3]; void sb(const hkV& pa, const hkV& pb, const hkV& qa, const hkV& qb, const hkV& ta, const hkV& tb); }; static inline void nm(hkV& v) { v.q = vec_madd(v.q, vec_splat(isq(d3(v.q, v.q)), 0), z4()); } static inline void s1(Tf& t, const hkV& pa, const hkV& qa, const hkV& ta) { hkV* x = t.c; x[0] = ta; nm(x[1]); nm(x[0]); t.g(2).q = crx(t.g(0).q, t.g(1).q); x[1] = qa; t.t = pa; } void RC::sb(const hkV& pa, const hkV& pb, const hkV& qa, const hkV& qb, const hkV& ta, const hkV& tb) { s1(a, pa, qa, ta); s1(b, pb, qb, tb); { hkV* p = m; const hkV* s = b.c; p[0] = s[0]; p[1] = s[1]; p[2] = s[2]; } }
// as ._ZN2RC2sbERK3hkVS2_S2_S2_S2_S2_ 00ded3d8