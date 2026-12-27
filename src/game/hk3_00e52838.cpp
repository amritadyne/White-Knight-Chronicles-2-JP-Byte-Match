// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e52838 { char m_bool; hkBool_00e52838() {} hkBool_00e52838(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e52838 { int m_finishing; };
struct hkThreadMemory_00e52838 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e52838* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e52838 { hkBaseObject_00e52838() {} virtual ~hkBaseObject_00e52838() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e52838 : hkBaseObject_00e52838 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e52838() { m_referenceCount = 1; } hkReferencedObject_00e52838(const hkReferencedObject_00e52838&) { m_referenceCount = 1; }
    hkReferencedObject_00e52838(hkFinishLoadedObjectFlag_00e52838) {}
    virtual ~hkReferencedObject_00e52838() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e52838* b = static_cast<hkReferencedObject_00e52838*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e52838* b = static_cast<hkReferencedObject_00e52838*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e52838> struct hkArray_00e52838 { T_00e52838* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e52838() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e52838(hkFinishLoadedObjectFlag_00e52838) {}
  ~hkArray_00e52838() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e52838), 24); }
  T_00e52838& operator[](int i) { return m_data[i]; } const T_00e52838& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e52838* begin() { return m_data; }
  void pushBack(const T_00e52838& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e52838)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e52838 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e52838* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e52838 { const char* n; u32 t; u32 w; }; struct E4_00e52838 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e52838* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00e52838*)p)->n = n; ((E3_00e52838*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00e52838* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e52838* e = (E4_00e52838*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00e52838 { V4 q; void sn(const hkV_00e52838& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct En_00e52838; struct Cd_00e52838 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void ty(); }; struct Fn_00e52838 { Fn_00e52838* nx; }; struct FL3_00e52838 { Fn_00e52838* h; int n; }; struct M3_00e52838 { u32 z[10]; FL3_00e52838 f[17]; void* al(int k, int s) { FL3_00e52838* q = &f[k]; Fn_00e52838* p = q->h; if (p) { q->n--; q->h = p->nx; } else p = (Fn_00e52838*)sl(k, s); return p; } void* sl(int k, int s) __asm__("fn_00c8e418"); }; extern __thread M3_00e52838* tls_3 __asm__("hkThreadMemory__s_threadMemoryInstance"); struct Md_00e52838 { u16 m_0; u16 a; u32 z[3]; u16 m_16; u16 b; u32 y[3]; hkV_00e52838 m_32, m_48; Md_00e52838() { m_0 = 24; m_16 = 64; } static void* operator new(__SIZE_TYPE__) { return tls_3->al(4, 44); } }; struct Ci_00e52838 { u32 z[5]; En_00e52838* m_20; }; extern "C" { Md_00e52838* fn_00e3b2f0(Ci_00e52838*, int); void fn_00e3c220(Ci_00e52838*, Cd_00e52838*, Md_00e52838*); } struct Cm_00e52838 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual Ci_00e52838* ci(); void sm(En_00e52838* e, int i, Cd_00e52838* d, const hkV_00e52838& a, const hkV_00e52838& b); };
void Cm_00e52838::sm(En_00e52838* e, int i, Cd_00e52838* d, const hkV_00e52838& a, const hkV_00e52838& b) { Ci_00e52838* c = ci(); if (!c) return; d->ty(); tm("TtSetMassChang"); Md_00e52838* m = fn_00e3b2f0(c, 24); if (!m) { m = new Md_00e52838; fn_00e3c220(c, d, m); } if (c->m_20 == e) { m->m_32 = a; m->m_48 = b; } else { m->m_32 = b; m->m_48 = a; } tm("Et"); }
// as ._ZN11Cm_00e528382smEP11En_00e52838iP11Cd_00e52838RK12hkV_00e52838S6_ 00e52838
