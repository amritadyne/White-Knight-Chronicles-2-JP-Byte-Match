#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct hkW { V4 q; hkW() {} hkW(const hkW& o) { q = o.q; } }; extern "C" { void fn_00c8f930(struct MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c90708(struct MM*, void*); } struct ND { ND* nx; }; struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM { char z[36]; int lim; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } }; extern __thread MM* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T> struct Hk { T* d; int n; int cap; Hk() { d = 0; n = 0; cap = 0x80000000; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_m, d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct Cx { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); }; struct Rp { u32 z[12]; }; struct Co { float m_4; Co() { m_4 = 3.40282e+38f; } virtual void a0(); virtual void a1(); ~Co() {} }; template <class T, int N> struct Ip { T* d; int n; int cap; T st[N] __attribute__((aligned(16))); Ip() : d(st), n(0), cap(0x80000000 | N) {} ~Ip() { if (cap >= 0) fn_00c8f930(tls_m, d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct W3519_m_16_0 : Ip<Rp, 8> { W3519_m_16_0() {} }; struct Ac : Co { volatile W3519_m_16_0 m_16; virtual void a0(); virtual void a1(); }; struct P1 { u64 z[4]; float m_32; u32 y; u64 x[7]; }; struct D6 { u64 a, b; }; struct Pi { D6 a, b, c, d, e, f; struct Q3 { hkV a, b, c; Q3() {} Q3(const Q3& o) : a(o.a), b(o.b), c(o.c) {} } q; }; struct Wd { u32 z[29]; const Pi* m_116; }; struct Pb { u32 z; Wd* m_8; virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual void gq(Cx* c, const Pi& i); }; struct Ph { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void cl(Cx* c, Co& o); u32 z[11]; Pb* m_48; u32 y[9]; float m_88, m_92; void g(Cx* c); };
void Ph::g(Cx* c) { c->a3(); Pb* p = m_48; { Pi i(*p->m_8->m_116); ((float*)&i)[8] += m_88 + m_92; p->gq(c, i); } Ac o; cl(c, o); }
// as ._ZN2Ph1gEP2Cx 00ef7c78