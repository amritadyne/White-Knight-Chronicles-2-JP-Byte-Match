#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern "C" { void fn_00c8f930(struct MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c90708(struct MM*, void*); } struct ND { ND* nx; }; struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM { char z[36]; int lim; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } }; extern __thread MM* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T> struct Hk { T* d; int n; int cap; Hk() { d = 0; n = 0; cap = 0x80000000; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_m, d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct Tf { hkV c0, c1, c2, c3; Tf() {} hkV& col(int i) { return (&c0)[i]; } const hkV& col(int i) const { return (&c0)[i]; } Tf(const Tf& o) { hkV* d = &c0; const hkV* s = &o.c0; hkV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } }; static inline void tp(hkV& o, const Tf& t, const hkV& p) { V4 x = vec_splat(p.q, 0), y = vec_splat(p.q, 1), z = vec_splat(p.q, 2); x = vec_madd(x, t.col(0).q, t.col(3).q); y = vec_madd(y, t.col(1).q, x); o.q = vec_madd(z, t.col(2).q, y); } static inline void tps(const Tf& f, const hkV* in, int n, hkV* out) { Tf t(f); int i = n - 1; do { tp(out[i], t, in[i]); } while (--i >= 0); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Ab { hkV m_0, m_16; void se() { m_0.q = spl(3.40282e+38f); m_16.q = spl(-3.40282e+38f); } }; struct Ry { hkV s, e; }; template <class T, int N> struct Ip { T* d; int n; int cap; T st[N] __attribute__((aligned(16))); Ip() : d(st), n(0), cap(0x80000000 | N) {} int cp() const { return cap & 0x3fffffff; } void rr(int k, int s) __asm__("fn_00c86700"); void ss(int k) { if (k > cp()) { int c2 = cp() * 2; rr(c2 > k ? c2 : k, sizeof(T)); } n = k; } ~Ip() { if (cap >= 0) fn_00c8f930(tls_m, d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct Rr { Ry* d; int n; int cap; }; struct Mr { u32 z[4]; Rr m_16; void ga(const Tf& t, float f, Ab& o) const; };
void Mr::ga(const Tf& t, float f, Ab& o) const { const Rr& m = m_16; Ip<Ry, 16> a; { const int k = m.n; a.ss(k); } tps(t, &m.d[0].s, 2 * m.n, &a.d[0].s); V4 mn = spl(3.40282e+38f), mx = spl(-3.40282e+38f); for (int i = 0; i < a.n; i++) { const Ry& r = a.d[i]; { const hkV& q = r.s; mn = vec_min(mn, q.q); mx = vec_max(mx, q.q); } { const hkV& q = r.e; mn = vec_min(mn, q.q); mx = vec_max(mx, q.q); } } o.m_0.q = mn; o.m_16.q = mx; }
// as ._ZNK2Mr2gaERK2TffR2Ab 00de6758