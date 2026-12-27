#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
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
struct hkV { V4 q; }; static inline V4 z4() { V4 z = {0,0,0,0}; return z; } static inline V4 dt3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 mk3(float a, float b, float c) { union { V4 q; float r[4]; } u; u.r[0] = a; u.r[1] = b; u.r[2] = c; u.r[3] = 0.0f; return u.q; } extern "C" { void fn_00c8f930(struct MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c90708(struct MM*, void*); } struct ND { ND* nx; }; struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM { char z[36]; int lim; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } }; extern __thread MM* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T> struct Hk { T* d; int n; int cap; Hk() { d = 0; n = 0; cap = 0x80000000; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_m, d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct Sv { const float* v; int n; int st; }; struct Bi { u32 a, b, c; u16 d; }; struct Hx; extern "C" int fn_00d45638(Bi*, const void*, int, int, int); extern "C" void fn_00c86700(void*, int, int); struct Ha : Hk<hkV> { void r(int, int) __asm__("fn_00c86700"); void rs(int n) { if ((cap & 0x3fffffff) < n) fn_00c86700(this, n, 16); } void ss(int k) { rs(k); n = k; } }; struct Q0 { u32 z[2]; Bi* m_8; int go(const void* v, int n, const Bi& b) { *m_8 = b; return fn_00d45638(m_8, v, n, 0, 0); } int go2(const Sv& s, const Bi& b) { return go(s.v, s.n, b); } int rc(const Sv& s, const Bi& b); };
int Q0::rc(const Sv& s, const Bi& b) {  if (s.st == 16) { const int n = s.n; const float* v = s.v; return go(v, n, b); } hkArray<hkV> a; const float* p0 = s.v; { const int n = s.n; if ((a.m_capacityAndFlags & 0x3fffffff) < n) fn_00c86700(&a, n, 16); a.m_size = n; } const float* p = p0; for (int i = 0; i < s.n; i++) { a[i].q = mk3(p[0], p[1], p[2]); p = (const float*)((const char*)p + s.st); } const hkV* q = 0; if (a.m_size) q = a.m_data; return go(q, a.m_size, b); }
// as ._ZN2Q02rcERK2SvRK2Bi 00d522b0