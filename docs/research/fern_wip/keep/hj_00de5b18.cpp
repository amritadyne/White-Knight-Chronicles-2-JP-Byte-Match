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
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Ab { hkV m_0, m_16; void se() { m_0.q = spl(3.40282e+38f); m_16.q = spl(-3.40282e+38f); } }; static inline void vmn(hkV& o, const hkV& a, const hkV& b) { o.q = vec_min(a.q, b.q); } static inline void vmx(hkV& o, const hkV& a, const hkV& b) { o.q = vec_max(a.q, b.q); } extern const V4 g_01219f40; static inline V4 ab2(V4 a) { return vec_andc(a, g_01219f40); } struct Tf { hkV c0, c1, c2, c3; const hkV& col(int i) const { return (&c0)[i]; } }; static inline V4 ab(V4 a) { return vec_andc(a, g_01219f40); } struct Cl { void fw_ga(const Tf& t, float f, Ab& o) const; virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void ga(const Tf& t, float f, Ab& o) const; u32 z[3]; float m_16; u32 y[3]; hkV m_32, m_48; u8 m_64; struct Ar { const Cl** d; int n; int c; const Cl* operator[](int i) const { return d[i]; } } m_68; }; static inline void cab(const Tf& t, const hkV& h, const hkV& c, float r, Ab& o) {  V4 ex = ab(vec_madd(vec_splat(h.q, 0), t.c0.q, z4())); V4 ey = ab(vec_madd(vec_splat(h.q, 1), t.col(1).q, z4())); V4 ez = ab(vec_madd(vec_splat(h.q, 2), t.col(2).q, z4())); ez = vec_add(ez, spl(r)); ex = vec_add(ex, ey); V4 p = vec_madd(vec_splat(c.q, 0), t.c0.q, t.c3.q); p = vec_madd(vec_splat(c.q, 1), t.col(1).q, p); p = vec_madd(vec_splat(c.q, 2), t.col(2).q, p); V4 e = vec_add(ex, ez); o.m_16.q = vec_add(e, p); o.m_0.q = vec_add(vec_sub(z4(), e), p);  }
__attribute__((always_inline)) inline void Cl::fw_ga(const Tf& t, float f, Ab& o) const { if (m_64) { cab(t, m_32, m_48, m_16 + f, o); } else { const Ar& r = m_68; r[0]->ga(t, f, o); for (int i = 1; i < r.n; i++) { Ab a; r[i]->ga(t, f, a); vmn(o.m_0, o.m_0, a.m_0); vmx(o.m_16, o.m_16, a.m_16); } } }
void f(u32 self, const Tf& t, float f, Ab& o) { ((const Cl*)self)->fw_ga(t, f, o); }
// as ._Z1fjRK2TffR2Ab 00de5b18
