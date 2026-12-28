// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e51ef4 { char m_bool; hkBool_00e51ef4() {} hkBool_00e51ef4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e51ef4 { int m_finishing; };
struct hkThreadMemory_00e51ef4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e51ef4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e51ef4 {  virtual ~hkBaseObject_00e51ef4() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e51ef4 : hkBaseObject_00e51ef4 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e51ef4() : m_referenceCount(1) {} 
    hkReferencedObject_00e51ef4(hkFinishLoadedObjectFlag_00e51ef4) {}
    virtual ~hkReferencedObject_00e51ef4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e51ef4* b = static_cast<hkReferencedObject_00e51ef4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e51ef4* b = static_cast<hkReferencedObject_00e51ef4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e51ef4> struct hkArray_00e51ef4 { T_00e51ef4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e51ef4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e51ef4(hkFinishLoadedObjectFlag_00e51ef4) {}
  ~hkArray_00e51ef4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e51ef4), 24); }
  T_00e51ef4& operator[](int i) { return m_data[i]; } const T_00e51ef4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e51ef4* begin() { return m_data; }
  void pushBack(const T_00e51ef4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e51ef4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e51ef4 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e51ef4* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e51ef4 { const char* n; u32 t; u32 w; }; struct E4_00e51ef4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e51ef4* s = tms; if (s->m_48 > s->m_16) { E3_00e51ef4* e = (E3_00e51ef4*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00e51ef4* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e51ef4* e = (E4_00e51ef4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct ND_00e51ef4 { ND_00e51ef4* nx; }; struct FL_00e51ef4 { ND_00e51ef4* h; int n; ND_00e51ef4* get() { ND_00e51ef4* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND_00e51ef4* p) { n++; p->nx = h; h = p; } }; struct MM_00e51ef4; extern "C" void fn_00c8e590(MM_00e51ef4*, int, void*, int); extern "C" void* fn_00c8e418(MM_00e51ef4*, int, int); struct MM_00e51ef4 { char z[36]; int lim; FL_00e51ef4 f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL_00e51ef4* q = &f[k]; q->put((ND_00e51ef4*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL_00e51ef4* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };
#define MT ((MM_00e51ef4*)TM)
struct Co_00e51ef4 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void ds(); }; struct Wo_00e51ef4; struct Mg_00e51ef4 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual void o15(); virtual void o16(); virtual Wo_00e51ef4* ci(); }; struct Bk_00e51ef4 { Bk_00e51ef4* nx; }; static inline ND_00e51ef4& alr(MM_00e51ef4* m, int k, int c) { FL_00e51ef4* q = &m->f[k]; ND_00e51ef4* r = q->h; if (r) { q->n--; q->h = r->nx; } else r = (ND_00e51ef4*)fn_00c8e418(m, k, c); return *r; } struct Da_00e51ef4 { float a, b; Da_00e51ef4(float x, float y) { a = x; b = y; } }; struct F1_00e51ef4 { float v; F1_00e51ef4() {} F1_00e51ef4(float x) : v(x) {} void s(float x) { v = x; } F1_00e51ef4& operator=(float x) { v = x; return *this; } }; static inline void sf(float& d, float v) { d = v; } static inline void sp(float* d, float v) { *d = v; } struct Cm_00e51ef4 { u16 m_0; u16 y[7]; u16 m_16; u32 zz[3]; float m_32, m_36; Cm_00e51ef4(float a, float b) { u64 h = (u32)this; m_0 = 23; m_16 = 48; ((Cm_00e51ef4*)(u32)h)->m_32 = a; ((Cm_00e51ef4*)(u32)h)->m_36 = b; } static void* operator new(unsigned int) { return &alr(MT, 3, 44); } }; extern "C" Cm_00e51ef4* fn_00e3b2f0(Wo_00e51ef4& w, int k); extern "C" void fn_00e3c220(Wo_00e51ef4& w, Co_00e51ef4* c, Cm_00e51ef4* m);
void f_00e51ef4(Mg_00e51ef4* g, float x, float y, Co_00e51ef4* c) { Wo_00e51ef4* w = g->ci(); if (w) { c->ds(); tm("TtSetSoftContact"); Cm_00e51ef4* m = fn_00e3b2f0(*w, 23); if (m) { m->m_32 = x; m->m_36 = y; } else { fn_00e3c220(*w, c, new Cm_00e51ef4(x, y)); } tm("Et"); } }
