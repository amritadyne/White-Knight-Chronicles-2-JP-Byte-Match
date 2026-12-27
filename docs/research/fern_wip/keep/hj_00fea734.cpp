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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const VB g_0122be10, g_0122be20; static inline V4 crx(V4 a, V4 b) { return vec_nmsub(vec_perm(a, a, g_0122be20), vec_perm(b, b, g_0122be10), vec_madd(vec_perm(a, a, g_0122be10), vec_perm(b, b, g_0122be20), z4())); } extern const VB g_0122be30; struct Ep { float z[6]; float e; }; extern const Ep g_0141e160; struct In { hkV pa, pb, d; float m_48; float y[3]; float m_64; }; struct Mo { hkV z[3]; hkV in; hkV cm; hkV r[3]; }; struct Ac { float m_0; float y[27]; float m_112; float z[3]; float m_128; float w[7]; const Mo* a; float v[3]; const Mo* b; }; struct Jc { hkV l; hkV a; hkV b; float m_48, m_52; float x[2]; float& w(hkV& v) { return ((float*)&v)[3]; } }; static inline V4 ro(const hkV* c, V4 v) { V4 r = vec_madd(vec_splat(v, 0), c[0].q, z4()); r = vec_madd(vec_splat(v, 1), c[1].q, r); return vec_madd(vec_splat(v, 2), c[2].q, r); } static inline V4 hs(V4 v) { V4 r = vec_add(v, vec_sld(v, v, 8)); return vec_add(r, vec_sld(r, r, 4)); } void f(const In& i, Ac& q, Jc*& o) { const float im = q.m_112; const float vi = q.m_128; const Mo& A = *q.a; const Mo& B = *q.b; o->l = i.d; const V4 ra = vec_sub(i.pa.q, A.cm.q); const V4 rb = vec_sub(i.pb.q, B.cm.q); o->a.q = ro(A.r, crx(ra, i.d.q)); o->b.q = ro(B.r, crx(i.d.q, rb)); V4 s = vec_madd(vec_madd(o->a.q, o->a.q, z4()), A.in.q, z4()); s = vec_add(s, vec_madd(vec_madd(o->b.q, o->b.q, z4()), B.in.q, z4())); const V4 ms = vec_add(A.in.q, B.in.q); s = vec_sel(s, ms, (__vector unsigned int)g_0122be30); const float dg = x0(hs(s)) + g_0141e160.e; ((float*)&o->b)[3] = dg; ((float*)&o->a)[3] = q.m_128 / dg; ((float*)&o->l)[3] = q.m_112 * x0(d3(vec_sub(i.pb.q, i.pa.q), i.d.q)); const float m = -q.m_0; const float c = i.m_64; const float k = i.m_48; Jc* p = o; o = p + 1; ((char*)p)[3] = 8; p->m_52 = m * c; p->m_48 = m * k; }
// as ._Z1fRK2InR2AcRP2Jc 00fea734