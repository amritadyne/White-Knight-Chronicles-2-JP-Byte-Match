#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3*)p)->n = n; ((E3*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV { V4 q; void sa(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; q = vec_splat(u.q, 0); } float& operator()(int i) { return ((float*)&q)[i]; } void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct En; struct Cd { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void ty(); }; struct Fn { Fn* nx; }; struct FL3 { Fn* h; int n; }; struct M3 { u32 z[10]; FL3 f[17]; void* al(int k, int s) { FL3* q = &f[k]; void* r = q->h; if (!r) { r = sl(k, s); } else { q->n--; q->h = ((Fn*)r)->nx; } return r; } void* sl(int k, int s) __asm__("fn_00c8e418"); }; extern __thread M3* tls_3 __asm__("hkThreadMemory__s_threadMemoryInstance"); static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Md { u16 m_0; u16 a; u32 z[3]; u16 m_16; u16 b; u32 y[3]; hkV m_32, m_48; Md() { m_0 = 24; m_16 = 64; } static void* operator new(__SIZE_TYPE__) { return tls_3->al(4, 44); } }; struct Ci { u32 z[5]; En* m_20; }; extern "C" { void* fn_00e3b2f0(Ci*, int); void fn_00e3c220(Ci*, Cd*, Md*); } struct Cm { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual Ci* ci(); void sm(En* e, Cd* d, const hkV& s); };
void Cm::sm(En* e, Cd* d, const hkV& s) { Ci* c = ci(); if (!c) return; d->ty(); tm("TtSetMassChang"); Md* m = (Md*)fn_00e3b2f0(c, 24); if (m) { if (c->m_20 == e) m->m_32 = s; else m->m_48 = s; if (m->m_32(3) == 0.0f && m->m_48(3) == 0.0f) { m->m_32(3) = 1.0f; m->m_48(3) = 1.0f; } } else { m = new Md; fn_00e3c220(c, d, m); if (c->m_20 == e) { m->m_32 = s; m->m_48.q = spl(1.0f); } else { m->m_32.q = spl(1.0f); m->m_48 = s; } } tm("Et"); }
// as ._ZN2Cm2smEP2EnP2CdRK3hkV 00e51c50
