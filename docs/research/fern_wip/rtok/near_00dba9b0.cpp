#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } struct Tf { hkV c0, c1, c2, c3; Tf() {} hkV& col(int i) { return (&c0)[i]; } const hkV& col(int i) const { return (&c0)[i]; } Tf(const Tf& o) { hkV* d = &c0; const hkV* s = &o.c0; hkV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } }; static inline void tp(hkV& o, const Tf& t, const hkV& p) { V4 x = vec_splat(p.q, 0), y = vec_splat(p.q, 1), z = vec_splat(p.q, 2); x = vec_madd(x, t.col(0).q, t.col(3).q); y = vec_madd(y, t.col(1).q, x); o.q = vec_madd(z, t.col(2).q, y); } static inline void tps(const Tf& f, const hkV* in, int n, hkV* out) { Tf t(f); int i = n - 1; do { tp(out[i], t, in[i]); } while (--i >= 0); } struct Cv { u32 z[4]; float m_16; u32 y[3]; hkV m_32[3]; }; struct Cd { const Cv* m_0; u32 m_4; const Tf* m_8; const Cd* m_12; }; struct In { u32 z[8]; float m_32; }; struct Rs { hkV n; float d; }; struct Ct { hkV p, n; }; extern "C" bool fn_00ede444(const hkV& p, const hkV* v, const void* c, Rs& r); static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
static inline __attribute__((always_inline)) u32 fw_f(const Cd& a, const Cd& b, const In& in, void* k, Ct* o)  { const Cv* s = a.m_0; const Cv* t = b.m_0; const hkV& ps = a.m_8->col(3); hkV tr[3]; tps(*b.m_8, t->m_32, 3, tr); Rs r; const int e = fn_00ede444(ps, tr, k, r); const float sum = t->m_16 + s->m_16; u32 rs = 0; if (sum + in.m_32 > r.d) { const float ds = r.d; const float w = ds - sum; const V4 nn = r.n.q; o->p.q = vec_madd(nn, spl(t->m_16 - ds), ps.q); hkV& on = o->n; on.q = nn; ((float*)&on)[3] = w; rs = 1; if (e) rs++; } return rs; }
u32 f(const Cd& a, const Cd& b, const In& in, void* k, Ct* o) { return fw_f(a, b, in, k, o); }
// as ._Z1fRK2CdS1_RK2InPvP2Ct 00dba9b0
