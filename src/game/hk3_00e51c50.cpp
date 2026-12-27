#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e51c50 { char m_bool; hkBool_00e51c50() {} hkBool_00e51c50(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e51c50 { int m_finishing; };
struct hkThreadMemory_00e51c50 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e51c50* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e51c50 { hkBaseObject_00e51c50() { }  hkBaseObject_00e51c50(int) {} virtual ~hkBaseObject_00e51c50() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e51c50 : hkBaseObject_00e51c50 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e51c50() { m_referenceCount = 1; } 
    hkReferencedObject_00e51c50(hkFinishLoadedObjectFlag_00e51c50) {}
    virtual ~hkReferencedObject_00e51c50() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e51c50* b = static_cast<hkReferencedObject_00e51c50*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e51c50* b = static_cast<hkReferencedObject_00e51c50*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e51c50> struct hkArray_00e51c50 { T_00e51c50* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e51c50() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e51c50(hkFinishLoadedObjectFlag_00e51c50) {}
  ~hkArray_00e51c50() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e51c50), 24); }
  T_00e51c50& operator[](int i) { return m_data[i]; } const T_00e51c50& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e51c50* begin() { return m_data; }
  void pushBack(const T_00e51c50& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e51c50)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e51c50 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e51c50* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e51c50 { const char* n; u32 t; u32 w; }; struct E4_00e51c50 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e51c50* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00e51c50*)p)->n = n; ((E3_00e51c50*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00e51c50* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e51c50* e = (E4_00e51c50*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00e51c50 { V4 q; void sa(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; q = vec_splat(u.q, 0); } float& operator()(int i) { return ((float*)&q)[i]; } void sn(const hkV_00e51c50& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct En_00e51c50; struct Cd_00e51c50 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void ty(); }; struct Fn_00e51c50 { Fn_00e51c50* nx; }; struct FL3_00e51c50 { Fn_00e51c50* h; int n; }; struct M3_00e51c50 { u32 z[10]; FL3_00e51c50 f[17]; void* al(int k, int s) { FL3_00e51c50* q = &f[k]; void* r = q->h; if (!r) { r = sl(k, s); } else { q->n--; q->h = ((Fn_00e51c50*)r)->nx; } return r; } void* sl(int k, int s) __asm__("fn_00c8e418"); }; extern __thread M3_00e51c50* tls_3 __asm__("hkThreadMemory__s_threadMemoryInstance"); static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Md_00e51c50 { u16 m_0; u16 a; u32 z[3]; u16 m_16; u16 b; u32 y[3]; hkV_00e51c50 m_32, m_48; Md_00e51c50() { m_0 = 24; m_16 = 64; } static void* operator new(__SIZE_TYPE__) { return tls_3->al(4, 44); } }; struct Ci_00e51c50 { u32 z[5]; En_00e51c50* m_20; }; extern "C" { void* fn_00e3b2f0(Ci_00e51c50*, int); void fn_00e3c220(Ci_00e51c50*, Cd_00e51c50*, Md_00e51c50*); } struct Cm_00e51c50 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual Ci_00e51c50* ci(); void sm(En_00e51c50* e, Cd_00e51c50* d, const hkV_00e51c50& s); };
void Cm_00e51c50::sm(En_00e51c50* e, Cd_00e51c50* d, const hkV_00e51c50& s) { Ci_00e51c50* c = ci(); if (!c) return; d->ty(); tm("TtSetMassChang"); Md_00e51c50* m = (Md_00e51c50*)fn_00e3b2f0(c, 24); if (m) { if (c->m_20 == e) m->m_32 = s; else m->m_48 = s; if (m->m_32(3) == 0.0f && m->m_48(3) == 0.0f) { m->m_32(3) = 1.0f; m->m_48(3) = 1.0f; } } else { m = new Md_00e51c50; fn_00e3c220(c, d, m); if (c->m_20 == e) { m->m_32 = s; m->m_48.q = spl(1.0f); } else { m->m_32.q = spl(1.0f); m->m_48 = s; } } tm("Et"); }
// as ._ZN11Cm_00e51c502smEP11En_00e51c50P11Cd_00e51c50RK12hkV_00e51c50 00e51c50
