// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e525f0 { char m_bool; hkBool_00e525f0() {} hkBool_00e525f0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e525f0 { int m_finishing; };
struct hkThreadMemory_00e525f0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e525f0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e525f0 { hkBaseObject_00e525f0() { }  hkBaseObject_00e525f0(int) {} virtual ~hkBaseObject_00e525f0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e525f0 : hkBaseObject_00e525f0 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e525f0() { m_referenceCount = 1; } 
    hkReferencedObject_00e525f0(hkFinishLoadedObjectFlag_00e525f0) {}
    virtual ~hkReferencedObject_00e525f0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e525f0* b = static_cast<hkReferencedObject_00e525f0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e525f0* b = static_cast<hkReferencedObject_00e525f0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e525f0> struct hkArray_00e525f0 { T_00e525f0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e525f0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e525f0(hkFinishLoadedObjectFlag_00e525f0) {}
  ~hkArray_00e525f0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e525f0), 24); }
  T_00e525f0& operator[](int i) { return m_data[i]; } const T_00e525f0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e525f0* begin() { return m_data; }
  void pushBack(const T_00e525f0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e525f0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e525f0 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e525f0* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e525f0 { const char* n; u32 t; u32 w; }; struct E4_00e525f0 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e525f0* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00e525f0*)p)->n = n; ((E3_00e525f0*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00e525f0* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e525f0* e = (E4_00e525f0*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00e525f0 { V4 q; void sn(const hkV_00e525f0& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct En_00e525f0; struct Cd_00e525f0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void ty(); }; struct Fn_00e525f0 { Fn_00e525f0* nx; }; struct FL3_00e525f0 { Fn_00e525f0* h; int n; }; struct M3_00e525f0 { u32 z[10]; FL3_00e525f0 f[17]; void* al(int k, int s) { FL3_00e525f0* q = &f[k]; void* r = q->h; if (!r) { r = sl(k, s); } else { q->n--; q->h = ((Fn_00e525f0*)r)->nx; } return r; } void* sl(int k, int s) __asm__("fn_00c8e418"); }; extern __thread M3_00e525f0* tls_3 __asm__("hkThreadMemory__s_threadMemoryInstance"); struct Md_00e525f0 { u16 m_0; u16 a; u32 z[3]; u16 m_16; u16 b; u32 y[3]; hkV_00e525f0 m_32, m_48; Md_00e525f0() { m_0 = 28; m_16 = 64; } static void* operator new(__SIZE_TYPE__) { return tls_3->al(4, 44); } }; struct Ci_00e525f0 { u32 z[5]; En_00e525f0* m_20; }; extern "C" { Md_00e525f0* fn_00e3b2f0(Ci_00e525f0*, int); void fn_00e3c220(Ci_00e525f0*, Cd_00e525f0*, Md_00e525f0*); } struct Cm_00e525f0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual Ci_00e525f0* ci(); void sm(En_00e525f0* e, int i, Cd_00e525f0* d, const hkV_00e525f0& a, const hkV_00e525f0& b); };
void Cm_00e525f0::sm(En_00e525f0* e, int i, Cd_00e525f0* d, const hkV_00e525f0& a, const hkV_00e525f0& b) { Ci_00e525f0* c = ci(); if (!c) return; d->ty(); tm("TtSetMassChang"); Md_00e525f0* m = fn_00e3b2f0(c, 28); if (!m) { m = new Md_00e525f0; fn_00e3c220(c, d, m); } if (c->m_20 == e) { m->m_32 = a; m->m_48 = b; } else { m->m_32 = b; m->m_48 = a; } tm("Et"); }
// as ._ZN11Cm_00e525f02smEP11En_00e525f0iP11Cd_00e525f0RK12hkV_00e525f0S6_ 00e525f0
